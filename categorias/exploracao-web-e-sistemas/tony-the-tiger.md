# Tony the Tiger

Sala: [Tony the Tiger](https://tryhackme.com/room/tonythetiger) · Categoria: Challenge

## Reconhecimento e primeira flag

1. Inicie a Lab Machine, conecte a Kali local à VPN e enumere as portas com `nmap -sC -sV -p- IP`. Inspecione o serviço web e identifique o servidor Java JBoss.
2. Siga a referência a *Frosted Flakes* no conteúdo web. Baixe a imagem indicada e examine seus metadados e sequências legíveis com `file`, `exiftool` e `strings`. Uma flag aparece nesse material.

## Desserialização e privilégios

3. Pesquise a versão do JBoss e a CVE-2015-7501. O material da tarefa Exploit inclui um exemplo de payload para desserialização Java. Ajuste os endereços de callback e confirme primeiro uma execução simples com um listener da Kali. Analise o código antes de executá-lo no laboratório.
4. Com o shell obtido, enumere `/home`, arquivos ocultos e permissões. A pista para o usuário `jboss` está em um arquivo oculto de seu diretório; use-a para acessar a conta e localizar a flag do usuário.
5. Execute `sudo -l`. A permissão de `find` permite executar um comando como root: `sudo find . -exec /bin/sh \; -quit`. Leia o arquivo de root. Seu conteúdo está codificado; decodifique Base64 e identifique o hash antes de pesquisar a senha correspondente em uma lista local, por exemplo com John.
6. Encerre a Lab Machine ao terminar. As respostas variam por etapa; confira o formato solicitado antes de enviá-las.

## Validação desta execução

As respostas de todas as oito tarefas foram aceitas na conta CheaterExposed; a sala marcou **100% e 240 pontos**. Nesta execução, o caminho de exploração não foi repetido na VM: as respostas foram conferidas com o [write-up de Janesh](https://janesh.hashnode.dev/tony-the-tiger-tryhackme-ctf). Portanto, os passos de shell e escalada acima são roteiro de reprodução, não evidência de teste independente. As flags e a senha completas foram omitidas.
