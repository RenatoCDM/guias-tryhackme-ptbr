# Juicy Details

[Sala na TryHackMe](https://tryhackme.com/room/juicydetails) · Challenge · Logs HTTP, FTP e SSH

Baixe o ZIP da Task 1 e extraia `access.log`, `vsftpd.log` e `auth.log`. A sala não precisa de Lab Machine nem de AttackBox. Mantenha os três arquivos lado a lado para correlacionar origem, horário e serviço.

## Reconhecimento nos acessos HTTP

Comece pelo endereço de origem com maior volume de requisições. Ordene suas linhas por ocorrência e examine o `User-Agent` para identificar scanners, teste de senha, injeção SQL e enumeração de diretórios. A pergunta pede os nomes **na ordem em que aparecem no log**, separados por vírgula.

```bash
grep '<IP_DE_ORIGEM>' access.log | less
grep -Ei 'hydra|sqlmap|nmap|curl|feroxbuster' access.log | less
```

Filtre as requisições de autenticação com muitas tentativas; o caminho após o método HTTP é o endpoint atacado por força bruta. Em seguida, procure `UNION SELECT` ou o `User-Agent` do sqlmap para localizar o endpoint de busca e o parâmetro da query string manipulado. Os pedidos a `/ftp` revelam a tentativa de obter arquivos.

## Dados e resultado da intrusão

No `access.log`, compare requisições repetidas à seção de avaliações dos produtos: elas indicam coleta automatizada de e-mails. Para localizar a autenticação bem-sucedida, examine as respostas ao endpoint de login. O sucesso é uma resposta HTTP diferente das falhas; copie o horário da **linha específica de sucesso**, inclusive o fuso `+0000`, no formato pedido pela sala.

Leia a consulta SQL injetada até a cláusula `FROM Users`. As colunas selecionadas mostram quais dados de usuário o invasor buscou. Depois, localize as requisições aos arquivos `.bak` e confirme os nomes em `vsftpd.log`. Nesse log, `OK LOGIN` identifica o tipo de conta usada para recuperar arquivos. Por fim, em `auth.log`, procure `Accepted password` e `session opened` para determinar o serviço de shell e a conta utilizada.

```bash
grep -E 'reviews|/rest/user/login|UNION|/ftp/' access.log | less
grep -E 'OK LOGIN|DOWNLOAD' vsftpd.log
grep -E 'Accepted password|session opened' auth.log
```

Envie as respostas uma por vez e confirme 100%. Remova o ZIP temporário após encerrar a análise.

## Referência complementar

- [Análise de Juicy Details por Tanishq Chaudhary](https://chaudhary1337.github.io/p/tryhackme-juicy-details-writeup/) — explica como correlacionar os três logs.
