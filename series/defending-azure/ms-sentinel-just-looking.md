# MS Sentinel: Just Looking

Guia para a sala [MS Sentinel: Just Looking](https://tryhackme.com/room/justlooking), do path Defending Azure. O exercício usa uma assinatura Azure temporária, um workspace do Microsoft Sentinel e registros históricos de autenticação e auditoria. As respostas completas não são publicadas aqui.

## 1. Preparar o laboratório

Na tarefa 1, entre no laboratório e aguarde o estado **Joined**. Copie o usuário, a senha e a **Temporary Access Pass** exibidos em **Credentials**. Entre no [portal Azure](https://portal.azure.com/) com essa conta temporária e abra o workspace do Microsoft Sentinel criado para a sua instância. O nome do workspace e o identificador da assinatura mudam entre sessões.

Na sala, use **Ingest Logs** e depois **Deploy Rules**. Aguarde a ingestão antes de consultar os dados. A indicação **Accepted** ao lado de Deploy Rules confirma o recebimento do pedido, mas não garante que a implantação das regras terminou. Em **Resource groups > seu grupo > Deployments**, confira o estado da implantação. Se a implantação falhar porque as tabelas ainda não existiam, as perguntas podem ser investigadas diretamente em **Microsoft Sentinel > Logs** depois que os dados aparecerem. Não é necessário aceitar uma nova implantação do Azure Marketplace só para responder às perguntas da sala.

## 2. Ajustar o período e conferir as tabelas

Em **Sentinel > Logs**, feche o catálogo de consultas se ele cobrir o editor e selecione **Modo KQL**. Defina um intervalo **Personalizado** que inclua os registros históricos; o intervalo padrão de 24 horas pode retornar zero linhas. Para os dados desta sala, um início em `2020-01-01` e um fim na data atual incluem os eventos fornecidos.

Execute separadamente:

```kusto
SigninLogs_CL | count
```

```kusto
AuditLogs_CL | count
```

Use os números apresentados na coluna `Count` para as duas perguntas da tarefa 2. O atalho de execução do editor é `Shift+Enter`.

Resposta: `###` e `##` (quantidades inteiras de registros)

## 3. Examinar as regras analíticas

Em **Sentinel > Configuration > Analytics**, procure os nomes das regras criadas pela implantação. Abra cada regra para conferir a consulta KQL, a frequência, as táticas e as técnicas MITRE. Se a implantação tiver falhado, abra **Resource groups > seu grupo > Deployments > implantação das regras > Template**: o modelo da própria instância contém as mesmas definições. Use a busca do navegador pelos títulos das regras.

As cinco perguntas da tarefa 3 pedem campos diferentes do modelo:

| Regra | Campo a examinar | Como interpretar |
| --- | --- | --- |
| Account Created and Deleted in Short Timeframe | `subTechniques` | Copie o identificador MITRE, incluindo o ponto e o sufixo. |
| Attempts to sign in to disabled accounts | `queryFrequency` | Converta a duração ISO 8601 `PTnH` em horas, usando `n` como a quantidade de horas. |
| Explicit MFA Deny | `query` | Leia o valor do filtro `ResultType`. |
| Brute force attack against Azure Portal | `query` | Leia a cadeia usada no filtro `AppDisplayName_s`. |
| Privileged Role Assigned Outside PIM | `query` | Leia a cadeia usada no filtro `Category`. |

Resposta: `T107...` (subtécnica MITRE)

Resposta: `#` (frequência em horas)

Resposta: `######` (código numérico)

Resposta: `Azu...` (nome do aplicativo)

Resposta: `Rol...` (categoria)

## 4. Investigar contas criadas e excluídas

Liste as operações de auditoria e depois filtre as exclusões:

```kusto
AuditLogs_CL
| summarize Eventos=count() by OperationName
| order by Eventos desc
```

```kusto
AuditLogs_CL
| where OperationName == "Delete user"
| extend Iniciador=tostring(todynamic(InitiatedBy_s).app.displayName),
         Alvo=tostring(todynamic(TargetResources_s)[0].userPrincipalName)
| project Iniciador, Alvo, AdditionalDetails_s
```

Conte os alvos distintos criados e excluídos dentro do intervalo da regra. `InitiatedBy_s` mostra o aplicativo responsável. Em `AdditionalDetails_s`, procure o `User-Agent` da automação e o identificador após a palavra `workflow`. O sufixo de UPN é a parte depois de `@` nos alvos. A tática está no campo `tactics` da regra **Account Created and Deleted in Short Timeframe**.

Resposta: `#` (quantidade de contas)

Resposta: `thm...` (aplicativo iniciador)

Resposta: `Ini...` (tática MITRE)

Resposta: `b3f...` (identificador do workflow)

Resposta: `try...` (sufixo UPN)

## 5. Investigar tentativa de acesso a conta desativada

A regra **Attempts to Sign in to Disabled Accounts** filtra um código `ResultType`. Use-o para localizar o registro correspondente:

```kusto
SigninLogs_CL
| where ResultType == "<RESULTTYPE_DA_REGRA>"
| project IPAddress, UserPrincipalName_s, ResultType,
          LocationDetails_s
```

O campo `LocationDetails_s` é JSON. A propriedade `city` fornece a cidade. A consulta abaixo a extrai diretamente:

```kusto
SigninLogs_CL
| where ResultType == "<RESULTTYPE_DA_REGRA>"
| extend Cidade=tostring(todynamic(LocationDetails_s).city)
| project IPAddress, Cidade, UserPrincipalName_s, ResultType
```

Resposta: `181...` (endereço IPv4)

Resposta: `Mia...` (cidade)

Resposta: `mar...` (UPN da conta)

Resposta: `#####` (código numérico da regra)

## 6. Investigar MFA negado

Abra a regra **Explicit MFA Deny** para ler a tática, a técnica MITRE e o código de erro. Consulte os registros que correspondem ao código:

```kusto
SigninLogs_CL
| where ResultType == "<RESULTTYPE_DA_REGRA>"
| project UserPrincipalName_s, ResultType,
          ConditionalAccessPolicies_s, MfaDetail_s, DeviceDetail_s
```

Em `ConditionalAccessPolicies_s`, leia `displayName` da política que exigiu MFA. Em `MfaDetail_s`, leia `authMethod`. Em `DeviceDetail_s`, o valor de `browser` contém o nome e a versão; a pergunta pede somente a versão. Para contar as entidades mapeadas, abra o incidente no Sentinel e examine **Entities**. O número de tipos em `entityMappings` da regra não substitui a contagem de entidades efetivamente associadas ao incidente.

Resposta: `Cre...` (tática MITRE)

Resposta: `Bru...` (técnica MITRE)

Resposta: `######` (código numérico de erro)

Resposta: `Sec...` (nome da política)

Resposta: `Mob...` (método de autenticação)

Resposta: `125...` (versão do navegador)

Resposta: `#` (quantidade de entidades)

## 7. Investigar a atribuição de função privilegiada

Consulte os eventos de gerenciamento de função e inspecione o JSON do iniciador e dos alvos:

```kusto
AuditLogs_CL
| where Category == "RoleManagement"
| project OperationName, InitiatedBy_s, TargetResources_s
```

Filtre mentalmente ou por KQL `OperationName == "Add member to role"`. Em `InitiatedBy_s.user`, identifique `userPrincipalName` e `ipAddress`. Em `TargetResources_s[0]`, leia `userPrincipalName` e a propriedade modificada `Role.DisplayName`. Compare os eventos de inclusão para encontrar o outro usuário alvo. O nome da tabela consultada é a resposta da pergunta sobre a origem do evento.

Resposta: `bre...` (UPN do iniciador)

Resposta: `Pri...` (nome da função)

Resposta: `Aud...` (tabela de auditoria)

Resposta: `usr...` (UPN do outro alvo)

Resposta: `2.5...` (endereço IPv4 iniciador)
