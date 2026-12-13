# Investigating Windows 2.0

Guia da sala [Investigating Windows 2.0](https://tryhackme.com/room/investigatingwindows2). Inicie somente a Lab Machine. Use a Kali local conectada à VPN para RDP, ou a área de trabalho remota embutida na página. O desafio pede a reconstrução de persistência, atividade de processos, resultados do Loki e uma regra YARA. Registre as respostas a partir da sua instância; os valores finais não constam neste guia.

## 1. Registro, tarefas e WMI

Comece pelas tarefas agendadas e compare seus comandos com os valores de inicialização do usuário:

```powershell
schtasks /query /fo LIST /v
reg query "HKCU\Environment"
reg query "HKLM\Software\Microsoft\Windows\CurrentVersion\Run"
```

Procure um comando repetido nos dois lugares. Para a primeira pergunta, o formulário espera o **caminho completo da chave e do valor**, não somente o nome do valor. Em seguida, examine `C:\Users\Administrator\Desktop\Tools\SysinternalsSuite`. Se uma ferramenta de processos fecha logo após abrir, investigue assinaturas WMI que reagem à criação desse executável:

```powershell
Get-WmiObject -Namespace root\subscription -Class __EventFilter |
  Select-Object Name,Query
Get-WmiObject -Namespace root\subscription -Class ActiveScriptEventConsumer |
  Select-Object Name,ScriptingEngine,ScriptText
Get-WmiObject -Namespace root\subscription -Class __FilterToConsumerBinding |
  Select-Object Filter,Consumer
```

O filtro fornece a consulta WQL literal; o consumer mostra a linguagem, o nome do outro script e o código do beacon. Nesse código, procure comentários de autoria de uma biblioteca de conversão Base64. Os nomes da empresa e seus dois domínios levam ao script de ataque; confirme o arquivo e seu diretório no disco da VM.

## 2. Processos de curta duração

Abra o Process Monitor da suíte Sysinternals e use **Tools → Process Tree** para observar nomes, pais e linhas de comando. Uma captura de alguns minutos mostra processos que aparecem periodicamente. Filtre por `Process Start` e clique duas vezes no primeiro evento; a aba **Event** contém quatro campos pedidos pela sala. Compare os horários com suas próprias ações para não confundir a atividade do analista com a do invasor.

Se a interface consumir muitos recursos, capture em segundo plano e exporte para CSV:

```powershell
& 'C:\Users\Administrator\Desktop\Tools\SysinternalsSuite\Procmon64.exe' /AcceptEula /Quiet /Minimized /BackingFile C:\cap.pml /Runtime 300
& 'C:\Users\Administrator\Desktop\Tools\SysinternalsSuite\Procmon64.exe' /OpenLog C:\cap.pml /SaveAs C:\cap.csv
Import-Csv C:\cap.csv | Where-Object { $_.Operation -eq 'Process Start' } |
  Select-Object -First 30
```

Confira também as operações de disco em busca de um processo incomum. Remova `cap.pml` e `cap.csv` quando terminar.

## 3. Loki e artefatos detectados

O executável está em `Desktop\Tools\loki_0.33.0\loki\loki.exe`. Salve a saída em arquivo para pesquisar os módulos e avisos:

```powershell
& 'C:\Users\Administrator\Desktop\Tools\loki_0.33.0\loki\loki.exe' -p C:\ --noprocscan -l C:\loki.log
Select-String C:\loki.log -Pattern 'MODULE','WARNING','FIRST_BYTES','MATCH','REASON','DESCRIPTION'
```

Observe a ordem exata dos módulos: há mais de uma linha `Init`, portanto identifique **qual módulo vem imediatamente depois** daquela indicada pela pergunta. Nos avisos WMI, anote o segundo filtro e a classe do quarto aviso. Nos alertas de arquivos, associe cada `FIRST_BYTES`, motivo, descrição e regra YARA ao arquivo correspondente. Uma varredura limitada a `C:\TMP` deixa de fora artefatos em `C:\Users\Public`; use o disco inteiro para as questões finais. Aguarde até a varredura passar por esse diretório antes de concluir que um binário não foi detectado.

## 4. Completar e testar a regra YARA

Em `Desktop\Tools`, localize a regra `.yar` incompleta. Cada string com `?` representa a forma de um valor que deve ser extraído do binário ausente dos resultados do Loki. Procure candidatos com `strings64.exe` e confira o nome original no cabeçalho PE, se necessário. Substitua os três marcadores por strings literais, preserve `condition: all of them` e teste:

```powershell
& 'C:\Users\Administrator\Desktop\Tools\SysinternalsSuite\strings64.exe' -accepteula C:\TMP\<BINARIO>.exe
& 'C:\Users\Administrator\Desktop\Tools\yara-v4.0.4-1544-win64\yara64.exe' C:\copia-da-regra.yar C:\TMP\<BINARIO>.exe
```

Para responder, use a grafia e a ordem pedidas no campo da sala. Confirme 100%, encerre a Lab Machine e apague capturas, logs e cópias temporárias. Os caminhos em `C:\` acima são da **VM do laboratório**, não do Windows local.
