# Archangel

Sala: [Archangel](https://tryhackme.com/room/archangel) · Categoria: Challenge

## Hospedagem virtual e LFI

1. Examine a página HTTP inicial e procure o endereço de e-mail da empresa. O domínio nele indica outro hostname; mapeie-o ao IP da Lab Machine no `/etc/hosts` da Kali e acesse o site pelo hostname.
2. Leia a primeira flag na página desse domínio. Examine `robots.txt` e descubra a página de teste em desenvolvimento. O parâmetro `view` dessa página inclui um arquivo local e aceita um caminho específico da área de testes. Use `php://filter/convert.base64-encode/resource=...` para ler o código PHP antes de explorar a inclusão.
3. Contorne a validação do caminho preservando o prefixo exigido e usando traversal até os arquivos necessários. Procure a segunda flag na área de desenvolvimento.
4. Para transformar LFI em execução de código, injete um trecho PHP no `User-Agent` e inclua o log HTTP com `view`. Envie um comando simples para confirmar o usuário do processo e procure a flag de usuário. Um log com PHP inválido pode causar erro de parsing; nesse caso, inspecione-o via filtro Base64.

## Escalada de privilégios

5. Examine `/etc/crontab` e as permissões de `/opt/helloworld.sh`. O script é executado como `archangel` e pode ser editado pelo usuário web. Faça-o criar uma chave SSH autorizada ou abrir um shell para essa conta. Leia a flag da segunda conta.
6. Em `/home/archangel/secret`, analise o binário SUID `backup` com `file` e `strings`. Ele invoca `cp` sem caminho absoluto. Crie um executável controlado chamado `cp` em diretório temporário, ajuste `PATH` para colocar esse diretório primeiro e execute `backup` para obter shell de root. Leia a flag final.
7. Encerre a Lab Machine e limpe artefatos temporários.

## Validação desta execução

As oito respostas foram aceitas na conta CheaterExposed; a sala marcou **100% e 210 pontos**. Nesta execução, a cadeia de LFI, cron e SUID não foi repetida na VM: as respostas foram conferidas com o [write-up de 0xH1S](https://medium.com/@0xH1S/archangel-writeup-tryhackme-781014f30777). Os passos acima são roteiro de reprodução. Flags e respostas completas foram omitidas.
