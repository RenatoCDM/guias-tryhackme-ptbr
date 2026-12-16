# Nax

Sala: [Nax](https://tryhackme.com/room/nax) · Categoria: Challenge

## Caminho de resolução

1. Inicie somente a Lab Machine e use a Kali local pela VPN. Enumere serviços com `nmap -sC -sV -p- IP` e examine a página HTTP e seu código-fonte.
2. A página apresenta símbolos de elementos químicos. Substitua cada símbolo pelo número atômico e interprete os números como códigos ASCII. O resultado aponta para um arquivo de imagem oculto na raiz web.
3. Baixe a imagem e execute `file` e `exiftool`. O campo **Artist** identifica o criador e sugere a linguagem Piet. Se o interpretador reclamar do formato PPM, converta uma cópia com GIMP ou ImageMagick e execute `npiet` sobre o PPM.
4. A saída do programa contém usuário e senha separados por `%`. Use-os no painel Nagios XI descoberto durante a enumeração. Identifique a versão instalada e pesquise a vulnerabilidade de execução remota autenticada correspondente.
5. No Metasploit, use `search nagios` e selecione o módulo de **plugins/check_plugin** para Nagios XI. Confirme com `info` a versão afetada e configure `RHOSTS`, `TARGETURI`, `USERNAME`, `PASSWORD` e `LHOST` (IP da VPN da Kali) com `show options` antes de executar.
6. Na sessão obtida, execute `id`, procure `user.txt` em `/home` e `root.txt` em `/root`. Encerre a Lab Machine após validar as respostas.

## Validação desta execução

A plataforma aceitou todas as dez tarefas e marcou 100% (240 pontos). As respostas foram verificadas na sala, mas o exploit não foi reexecutado nesta instância; os passos de exploração foram conferidos com as análises de [aldeid](https://www.aldeid.com/wiki/TryHackMe-Nax) e [Steflan Security](https://steflan-security.com/tryhackme-nax-walkthrough/). Nenhuma flag ou senha é reproduzida neste guia.
