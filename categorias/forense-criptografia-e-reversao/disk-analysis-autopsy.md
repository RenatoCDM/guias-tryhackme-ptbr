# Disk Analysis & Autopsy

[Sala na TryHackMe](https://tryhackme.com/room/autopsy2ze0) · Challenge · Forense de disco Windows

## Preparação

Inicie a Lab Machine e abra o caso do Autopsy que está no desktop da VM. Se a fonte de dados estiver indisponível, indique novamente o caminho da imagem `HASAN2.E01` na pasta `Case Files`. Os módulos de ingestão já foram executados. A sala fornece acesso RDP à mesma máquina, caso a visualização integrada não seja suficiente; não é necessário iniciar a AttackBox.

## Sistema e usuários

Em **Data Sources → HASAN2.E01 → File Metadata**, anote o MD5 do contêiner. Em **Results → Extracted Content → Operating System Information**, abra `SYSTEM` para obter o nome do computador. Em **Operating System User Account**, ordene a coluna de usuário alfabeticamente e depois a de último acesso para localizar a conta que entrou por último. Confira se a resposta da lista usa vírgulas e a capitalização exibida no Autopsy.

## Rede e programas

Abra `Vol3/Program Files (x86)/Look@LAN/irunin.ini`. As variáveis de IP e interface de rede fornecem o endereço IP e o MAC; escreva o MAC com hífens. O diretório também identifica o programa de monitoramento. Para o modelo da placa, abra o hive `SOFTWARE` em **Operating System Information** e siga `ROOT/Microsoft/Windows NT/CurrentVersion/NetworkCards/2`; leia o campo `Description`.

## Navegador, imagem e PowerShell

Em **Results → Extracted Content → Web Bookmarks**, filtre o favorito do Google Maps e extraia suas coordenadas no formato solicitado. Em **Images/Videos**, percorra as pastas dos usuários, especialmente os temas e papéis de parede, até encontrar a imagem que contém um nome completo. Se a prévia estiver pequena, exporte a imagem e abra-a na VM.

Para a primeira flag de um arquivo alterado, leia `Users/<usuária>/AppData/Roaming/Microsoft/Windows/PowerShell/PSReadLine/ConsoleHost_history.txt`. A linha que substitui texto registra o valor anterior. No Desktop da mesma usuária, examine `exploit.ps1` e extraia a mensagem dirigida ao proprietário. **Máscaras:** `flag{...}` e `Flag{...}`; não use o valor final do arquivo modificado para a primeira pergunta.

## Ferramentas e arquivo YARA

O histórico do Defender em `ProgramData/Microsoft/Windows Defender/Scans/History/Service/DetectionHistory/02` aponta para duas ferramentas de extração de senhas. Registre seus nomes em ordem alfabética. Procure também arquivos `.yar` dentro de arquivos compactados em `Users/*/Downloads`; no conteúdo da regra, leia a metainformação `author`. Finalmente, busque em Downloads uma archive relacionada a **MS-NRPC/ZeroLogon** e copie o nome completo, incluindo espaços e a extensão `.zip`.

Envie uma resposta por vez, confirme **Correct Answer** e encerre a Lab Machine ao concluir.
