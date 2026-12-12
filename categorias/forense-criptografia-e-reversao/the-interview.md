# The Interview

Guia da sala [The Interview](https://tryhackme.com/room/theinterview). A investigação parte de uma imagem E01 de Windows e reúne e-mail, projeto .NET, histórico do Defender e análise estática de um payload. Inicie somente a Lab Machine; a AttackBox não é necessária.

## 1. Montagem e linha do tempo

Na estação forense, abra `capture.E01` no FTK Imager e monte o volume como somente leitura. Identifique o perfil do usuário e preserve os caminhos e horários encontrados. Comece pelo e-mail de avaliação técnica e seus anexos; o remetente fornece o primeiro indicador. Extraia o arquivo de projeto recebido e procure comandos de compilação suspeitos, especialmente alvos `Target` e tarefas `Exec` em `.csproj`. O projeto pode disparar uma etapa maliciosa durante o build, sem que o código principal pareça suspeito.

## 2. Stager e payload

Leia o comando de build sem executá-lo. Siga o script acionado por ele e identifique a URL completa de download do executável. Correlacione o nome do arquivo com os artefatos do perfil, incluindo `AppData\Local\Temp`. Se o binário não estiver mais no diretório, verifique se o Microsoft Defender o colocou em quarentena.

O histórico fica em `ProgramData\Microsoft\Windows Defender\Scans\History\Service\DetectionHistory`. Os registros contêm strings em Unicode. No PowerShell da estação forense, a partir de `Service`, a pesquisa recursiva abaixo recupera o campo de hash associado ao caminho do executável:

```powershell
Get-ChildItem -Recurse -File |
  Select-String -Pattern 'ThreatTrackingSha256' -Encoding Unicode
```

Confirme que o campo pertence ao arquivo indicado pela URL e copie somente os 64 caracteres hexadecimais do SHA-256. A saída pode conter bytes não textuais e quebrar a linha no console. Não é necessário restaurar ou executar o malware.

## 3. Análise estática do comportamento

Examine o executável em um descompilador .NET, como dnSpy, e acompanhe a rotina que cria usuários e altera o grupo local `Administrators`. O nome da conta aparece como argumento da operação, não como nome do processo. Em seguida, localize a rotina de criptografia do relatório. Inspecione o material usado para derivar a chave e a transformação aplicada aos dados; decodifique apenas o necessário para responder, em ambiente isolado.

Por fim, recupere o texto protegido do relatório com a chave identificada e procure a flag. Confira o formato `THM{...}` antes de enviá-la à sala. As respostas completas, inclusive hash, conta, chave e flag, ficam fora deste guia.

## 4. Conferência

Responda às sete perguntas na ordem dos artefatos: remetente, arquivo iniciador, URL, SHA-256, conta local, chave e flag. Confira o progresso de 100% e encerre a Lab Machine.
