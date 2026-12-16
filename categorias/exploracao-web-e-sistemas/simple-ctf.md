# Simple CTF

- Sala: [TryHackMe — Simple CTF](https://tryhackme.com/room/easyctf)
- Categoria: exploração web e sistemas
- Técnica central: SQL injection no CMS Made Simple e elevação de privilégios via Vim.

## Reconhecimento

Inicie a máquina da sala e faça uma varredura de serviços. Anote a porta não padrão do SSH, além de FTP e HTTP. Enumere os diretórios web com `gobuster dir` ou ferramenta equivalente. O caminho `/simple` expõe o CMS Made Simple; confira sua versão no rodapé e nas páginas de administração.

## Acesso inicial

A versão instalada está associada à **CVE-2019-9053**, uma SQL injection cega sem autenticação. Estude o código do exploit antes de executá-lo e aponte-o para a instalação do CMS. Ele permite extrair o nome de usuário, o hash e o salt. Quebre o hash usando um modo de hash com salt compatível; confirme o formato usado pelo exploit em vez de tratar a sequência como MD5 puro.

Use as credenciais recuperadas no SSH, passando a porta encontrada na enumeração. A prova do usuário fica no diretório pessoal.

## Elevação de privilégios

Execute `sudo -l`. O usuário pode abrir o Vim com privilégios; dentro do editor, `:!/bin/sh` inicia um shell com esses privilégios. Confirme a identidade com `id` e leia a prova em `/root`.

## Referências

- [CVE-2019-9053 no NVD](https://nvd.nist.gov/vuln/detail/CVE-2019-9053)
- [GTFOBins — Vim](https://gtfobins.github.io/gtfobins/vim/)
- [Walkthrough de apoio](https://cipherssecurity.com/tryhackme-simple-ctf-walkthrough/)
