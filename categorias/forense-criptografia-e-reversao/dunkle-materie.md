# Dunkle Materie

[Sala na TryHackMe](https://tryhackme.com/room/dunklematerieptxc9) · Challenge · ProcDOT, Procmon, PCAP e ransomware

Inicie a Lab Machine disponibilizada pela sala e abra os arquivos de análise no ProcDOT. Importe o CSV do Procmon e o PCAP; selecione o processo suspeito no **Launcher**. O executável de ransomware imita `explorer.exe` com um erro de grafia e aparece no diretório temporário do usuário de vendas. Registre os dois PIDs gerados, respeitando a ordem exibida na ferramenta.

## Processos, rede e registro

Na segunda instância do executável, siga as conexões HTTP POST. Anote os dois domínios de C2 e resolva cada um para seu IP; a resposta pede pares separados por vírgula, sem espaços. No Wireshark, filtre `http.request.method == "POST"` e use **Follow TCP Stream** para identificar o User-Agent. A resposta de bloqueio em uma das conexões mostra o serviço de segurança em nuvem.

No grafo do ProcDOT, siga a operação em `HKCU\Control Panel\Desktop\Wallpaper`. O valor aponta para um bitmap em `C:\ProgramData`. Anote o nome do arquivo e acompanhe tanto o processo que escreve no registro quanto seu processo pai. **A questão sobre o PID foi atualizada:** writeups antigos indicam o processo filho, mas a plataforma aceitou o PID da instância pai que iniciou a cadeia. Confira a relação no grafo antes de responder. Procure também a gravação em `HKLM\SYSTEM\MountedDevices\DosDevices` para obter a letra de unidade solicitada.

Por fim, pesquise os domínios, IPs e características do executável em fontes de inteligência de ameaças. Confirme o nome da família de ransomware pelo conjunto de IOCs, não apenas pelo título da sala. Encerre a Lab Machine quando terminar. O guia não inclui os valores finais das respostas.

## Referências complementares

- [Análise dos artefatos no ProcDOT](https://infophreak.com/tryhackme-dunkle-materie-writeup/).
- [Atribuição da família de ransomware](https://readmedium.com/tryhackme-writeup-dunkle-materie-d87df3c02bea).
