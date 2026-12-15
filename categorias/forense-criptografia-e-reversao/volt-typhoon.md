# Volt Typhoon

[Sala na TryHackMe](https://tryhackme.com/room/volttyphoon) · Challenge · Threat hunting com Splunk

## Preparação e linha do tempo

Inicie apenas a Lab Machine. A instância oferece Splunk na porta `8000`; conecte uma Kali local à VPN da sala e use as credenciais exibidas na tarefa. Ajuste o seletor de tempo do Splunk para **All time**, pois os registros da investigação são históricos. Comece pelos tipos de fonte:

```spl
index=* | stats count by sourcetype source
```

O caso reúne logs de ADSelfService Plus, WMIC e PowerShell. Registre horário, usuário, host, IP e linha de comando de cada evento suspeito em uma tabela de trabalho. Uma conta legítima é usada tanto por atividades normais quanto pelo invasor; a correlação por comportamento e horário é essencial.

## Acesso inicial e execução

Nos eventos de `sourcetype=adss`, filtre a conta de Dean, ordene por `_time` e localize a sequência de tentativas de desbloqueio, sucesso e **Password Change**. A pergunta pede o horário da alteração, não de eventos posteriores de reset. Observe a criação de uma nova conta administrativa pouco depois, a partir da mesma origem.

Em `sourcetype=wmic`, pesquise `/node` e `logicaldisk` para achar o comando de inventário de discos. Preserve espaços e vírgulas exatamente como registrados. Pesquise depois `ntdsutil`, `xcopy` e `7z`: a sequência cria uma cópia do AD, move a base para o servidor web e a comprime. O argumento `-p` do 7-Zip mostra a senha do arquivo; não publique a senha em um relatório aberto.

## Persistência e evasão

Pesquise `certutil -decode`. Relacione o arquivo que recebe o Base64 com a saída `.aspx` e anote **o diretório** de destino, sem o nome do arquivo. Em `sourcetype=powershell`, localize a remoção do valor `MRU0` do cliente RDP e identifique o cmdlet empregado. No histórico WMIC, veja a renomeação do arquivo `7z` para outra extensão. Para a pergunta sobre virtualização, leia o caminho completo do hive consultado na pesquisa por propriedades `*Virtual*`.

## Credenciais, movimentação e coleta

Filtre `reg query` e agrupe as consultas por produto para identificar os três programas cujas configurações podem guardar acesso remoto. Informe-os em ordem alfabética, separados por vírgula e espaço. A execução do Mimikatz está dentro de um comando PowerShell com `-E`; copie a cadeia Base64 do evento, decodifique localmente e use a **linha completa**, com aspas, ponto e vírgula e argumentos:

```python
import base64
print(base64.b64decode("<CADEIA_BASE64>").decode())
```

Em seguida, procure `wevtutil qe` e liste os IDs de eventos distintos em ordem crescente. Uma linha `Copy-Item` move o web shell para `server-02`; o nome de destino é o solicitado. Outras linhas `Copy-Item` copiam três arquivos anuais de `FinanceBackup` para uma pasta de staging. Diferencie os arquivos de origem dos caminhos de destino.

## C2 e limpeza

Pesquise `netsh interface portproxy add`. A resposta pede `connectaddress` e `connectport`, nessa ordem, separados por espaço; `listenaddress` e `listenport` são parâmetros diferentes. Por fim, filtre `wevtutil cl` para identificar os quatro logs apagados, na ordem vista no comando.

Valide cada resposta individualmente, com alguns segundos entre envios, confirme 100% e encerre a Lab Machine.
