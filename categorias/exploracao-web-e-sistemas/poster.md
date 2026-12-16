# Poster

[Sala na TryHackMe](https://tryhackme.com/room/poster) · Challenge · PostgreSQL, Metasploit e credenciais reutilizadas

## Serviço de banco de dados

Inicie apenas a Lab Machine e use a Kali local conectada à VPN da TryHackMe. Varra o IP com `nmap -Pn -sC -sV -p- <IP>`; identifique o RDBMS exposto e sua porta. No `msfconsole`, pesquise módulos PostgreSQL por função, em vez de escolher pelo índice de uma lista que muda entre versões:

```text
search postgres
use auxiliary/scanner/postgres/postgres_login
set RHOSTS <IP_DA_SALA>
run
```

Anote o par de credenciais aceito. Com ele, o módulo `auxiliary/admin/postgres/postgres_sql` executa `select version()` para confirmar a versão. O módulo `auxiliary/scanner/postgres/postgres_hashdump` lista hashes de usuários; conte apenas as linhas de usuários retornadas. `auxiliary/admin/postgres/postgres_readfile` permite ler um arquivo escolhido, como `/etc/passwd`, com a conta autenticada.

## Execução e usuários locais

Procure o módulo de exploração cujo nome descreve `COPY FROM PROGRAM` e configure `RHOSTS`, credenciais e `LHOST` para o IP da interface VPN da Kali. Se o módulo falhar ao criar tabela temporária, altere a opção `TABLENAME` para um nome ainda não existente e execute novamente.

O shell inicial é da conta PostgreSQL. Faça `id`, examine `/home`, leia os arquivos de configuração web em `/var/www/html` e confira se alguma senha de banco foi reutilizada por um usuário local. A flag de usuário está protegida pela conta dona do arquivo; use `su` com a credencial obtida para lê-la. Depois confira `sudo -l` nessa conta e, se a regra permitir, leia `/root/root.txt`.

Envie os caminhos completos dos módulos sem abreviar, confirme 100% na sala e encerre a Lab Machine.

## Referência complementar

- [Análise de Poster no aldeid](https://www.aldeid.com/wiki/TryHackMe-Poster) — detalha a enumeração PostgreSQL e o pivô para o usuário local.
