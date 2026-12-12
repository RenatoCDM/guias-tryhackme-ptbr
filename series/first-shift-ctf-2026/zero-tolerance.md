# Zero Tolerance

Guia da sala [Zero Tolerance](https://tryhackme.com/room/zerotolerance). Reconstrua a cadeia de ataque com os logs do Splunk e a coleta KAPE indicada na tarefa. Use a Kali local para abrir o arquivo `Artifacts.7z`; não é preciso iniciar a AttackBox.

## 1. Identificar a entrada

Inicie apenas a **Lab Machine** e aguarde o Splunk carregar. Liste os hosts e investigue eventos de criação de processo, conexões e arquivos no horário do alerta. Pesquise o processo `mshta.exe`, sua linha de comando e seu processo pai. A ligação com `explorer.exe` sugere que o usuário abriu um atalho ou arquivo apresentado como documento. Na coleta KAPE, confira o conteúdo de `Downloads`, os atalhos `.lnk` e os registros de arquivo baixado. Distinga o arquivo que o usuário abriu do executável legítimo usado para executar o código. Classifique a ação pela subtécnica **User Execution: Malicious File** do MITRE ATT&CK.

Consultas iniciais úteis:

```spl
index=* EventCode=1 (Image="*\\mshta.exe" OR ParentImage="*\\mshta.exe")
| table _time host Image ParentImage CommandLine ProcessId ParentProcessId
| sort _time
```

```spl
index=* EventCode=3
| stats count by host Image DestinationIp DestinationPort
| sort -count
```

## 2. Seguir a execução e a persistência

Use o endereço externo e o processo de beaconing para voltar aos eventos de criação de processo e alteração de registro. Filtre os eventos Sysmon 12, 13 e 14; observe os valores de `Run` ou `RunOnce` criados pelo mesmo processo. Depois procure os blocos PowerShell 4104 e as linhas de comando relacionadas a despejo de credenciais e mudanças no Microsoft Defender. Registre a ferramenta e o parâmetro conforme aparecem nos eventos.

Para o movimento lateral, correlacione o processo de administração remota com o PID da criação do processo. Nos eventos de autenticação 4624 do host de destino, encontre o primeiro logon bem-sucedido vindo da estação inicial. Confira o fuso e use o formato de data solicitado pela sala.

## 3. Analisar a coleta no servidor

Na árvore KAPE do servidor de backup, examine o script PowerShell em `C/Windows/Temp`. A variável `$extensions` mostra a ordem das extensões procuradas; leia os quatro primeiros itens. Mais abaixo, o script define o nome do arquivo compactado e troca a extensão `.zip` por `.dat`. Combine esse nome com o diretório temporário do usuário que executou o script e confirme no sistema de arquivos coletado.

Uma busca local ajuda a encontrar o script e o artefato de staging:

```bash
find Artifacts -type f \( -name 'Setup-BackupServer.ps1' -o -name 'sysbackup_*.dat' \)
```

Valide cada resposta no TryHackMe. Encerre a Lab Machine e remova a cópia local dos artefatos ao terminar.

Resposta: `THM{...}`

Referência complementar: [análise de 0xOG](https://systemweakness.com/first-shift-ctf-zero-tolerance-tryhackme-de597acc0ea5).

[Voltar ao índice First Shift](README.md)
