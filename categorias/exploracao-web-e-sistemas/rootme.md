# RootMe

Sala: [RootMe](https://tryhackme.com/room/rrootme) · Categoria: Challenge

## Enumeração

1. Inicie a Lab Machine e conecte a Kali local à VPN. Faça `nmap -sC -sV -Pn IP` para identificar SSH e Apache e anote a versão exibida.
2. Enumere diretórios com `gobuster dir -u http://IP/ -w /usr/share/wordlists/dirb/common.txt`. O diretório do painel contém um formulário de upload; o diretório de uploads serve os arquivos enviados.

## Upload e execução

3. Envie primeiro um arquivo de teste `.php` e observe o bloqueio. Troque para uma extensão PHP alternativa, como `.phtml`, para avaliar a validação. Uma rotina curta que executa um comando indicado por parâmetro ajuda a confirmar o acesso com `id` antes de tentar uma shell interativa.
4. Acesse o arquivo em `/uploads/NOME.phtml` e localize `user.txt` a partir do contexto do servidor web. Uma busca restrita em `/var/www` evita vasculhar o sistema inteiro desnecessariamente.

## Escalada

5. Procure binários SUID com `find / -type f -perm -4000 2>/dev/null`. Inspecione os caminhos de Python encontrados com `ls -l` para identificar o interpretador pertencente a root com bit SUID.
6. Use o interpretador para ajustar o UID efetivo e executar um comando privilegiado. Exemplo: `/usr/bin/python2.7 -c 'import os; os.setuid(0); os.system("id")'`. Confirme `uid=0` e leia `/root/root.txt`.
7. Encerre a Lab Machine e remova os arquivos de teste da Kali. O próprio encerramento da VM descarta o upload no alvo.
