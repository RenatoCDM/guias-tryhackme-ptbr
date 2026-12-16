# kiba

Sala: [kiba](https://tryhackme.com/room/kiba) · Categoria: Challenge

1. Inicie a Lab Machine, aguarde a configuração dos serviços e enumere as portas. O Kibana fica na porta `5601`. Consulte a versão no painel ou nos arquivos da instalação.
2. Pesquise a vulnerabilidade de *prototype pollution* que afeta essa versão. A CVE-2019-7609 permite execução de código pela interface Timelion. Revise o payload de prova de conceito antes de usá-lo e configure o endereço da interface VPN da Kali para receber um shell.
3. Com acesso como o usuário da aplicação, leia `user.txt` em seu diretório. Enumere capabilities de forma recursiva com `getcap -r / 2>/dev/null`.
4. Analise o executável Python localizado em `.hackmeplease`: ele possui `cap_setuid`. Invoque esse binário para chamar `os.setuid(0)` e abrir um shell. Confirme `id` e leia `/root/root.txt`.
5. Encerre a VM e limpe arquivos temporários do exploit.
