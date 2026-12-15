# REvil Corp

[Sala na TryHackMe](https://tryhackme.com/room/revilcorp) · Challenge · Resposta a incidente com Redline

## Preparação

Inicie a Lab Machine e abra `Desktop/Analysis File/Mandiant Analysis` no Redline. O carregamento pode levar alguns minutos. A sala também fornece RDP para a máquina alvo; a AttackBox não é necessária. Os artefatos já foram coletados, portanto a análise ocorre na interface do Redline.

## Identidade, sistema e download

Em **System Information**, examine o usuário conectado e a edição, build e service pack do Windows. Em **File Download History**, identifique o executável baixado pelo usuário e a URL de origem completa. Abra os detalhes do arquivo para anotar seu MD5 e tamanho. Na resposta do tamanho, use **somente o número** em kilobytes, sem `KB`.

## Efeito do ransomware

Na **Timeline**, filtre pela extensão acrescentada aos arquivos. Conte os registros de arquivos renomeados, evitando somar a nota de resgate e outros artefatos. Procure um bitmap `.bmp` em `AppData\Local\Temp` que foi usado como wallpaper e copie o caminho absoluto. No Desktop, anote o nome completo da nota de resgate, incluindo a extensão.

Examine `C:\Users\<USUARIO>\Favorites\Links for United States\` para localizar o arquivo que também recebeu a extensão do ransomware. No Desktop, mostre arquivos ocultos e ordene por tamanho para achar o arquivo de **0 bytes**. Esses caminhos e nomes são indicadores distintos; confirme cada um no artefato correspondente.

## Recuperação tentada e atribuição

Em **File Download History** ou nos metadados de arquivo, localize o decryptor obtido pela vítima e registre seu MD5, que difere do MD5 do malware. Compare a nota de resgate com o histórico do navegador para achar a URL de descriptografia gratuita, incluindo o identificador no caminho. Por fim, pesquise os nomes alternativos da família de ransomware e envie os três em ordem alfabética, separados por vírgulas.

Confirme **Correct Answer** em cada pergunta, aguarde alguns segundos entre envios e desligue a VM após o progresso de 100%.
