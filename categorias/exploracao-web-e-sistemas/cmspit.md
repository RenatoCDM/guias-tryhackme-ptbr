# CMSpit

[Sala na TryHackMe](https://tryhackme.com/room/cmspit) · Challenge · Cockpit CMS, MongoDB e ExifTool

Inicie apenas a **Lab Machine** e conecte a Kali local à VPN da TryHackMe. Anote o IP e faça reconhecimento com `nmap -Pn -sC -sV -p- <IP>`. No serviço HTTP, identifique o CMS e sua versão pelo HTML e pelos arquivos JavaScript carregados. A versão vulnerável pode ser comparada aos avisos de [CVE-2020-35846 e CVE-2020-35847](https://docs.rapid7.com/release-notes/metasploit/20210426/).

## Enumeração e acesso ao CMS

Examine o fluxo de autenticação e as rotas `/auth/check` e `/auth/resetpassword`. A primeira permite enumerar contas mediante injeção NoSQL; a segunda está associada à redefinição de senhas. O módulo Metasploit `exploit/multi/http/cockpit_cms_rce` implementa essa cadeia. Configure `RHOSTS` e `LHOST` para a interface VPN da Kali, liste os usuários e redefina a senha de uma conta com acesso administrativo. Registre o número de usuários retornados e, após entrar no painel, confira a seção **Accounts** para o email solicitado.

No painel, abra o **Finder**. Examine os arquivos do site em busca da flag web. Se precisar de um shell, confirme o local gravável e a extensão executável antes de enviar um arquivo PHP de teste; abra o arquivo no navegador com um listener ativo na Kali. Verifique o usuário do processo com `id` e localize a aplicação em `/var/www/html/cockpit`.

## Banco de dados e conta local

Enumere `/home` e os arquivos ocultos do usuário local. O histórico `/home/stux/.dbshell` contém comandos usados no MongoDB e pode revelar a coleção da flag e credenciais. Confirme a flag na coleção indicada e teste a senha encontrada para acesso SSH como `stux`; então leia `user.txt` com as permissões desse usuário.

## Elevação de privilégios

Execute `sudo -l` e identifique o binário permitido. O ExifTool vulnerável a [CVE-2021-22204](https://nvd.nist.gov/vuln/detail/CVE-2021-22204) processa metadados de arquivos DJVU; o utilitário `djvumake` cria o arquivo de prova de conceito. Prepare o payload na Kali, transfira-o para a Lab Machine e execute o binário somente na forma autorizada pela regra de sudo. Confirme o usuário efetivo com `id` antes de ler `root.txt`.

As flags e o email completos não estão no guia. Encerre a Lab Machine ao terminar.

## Referências complementares

- [Análise da exploração do Cockpit e da elevação via ExifTool](https://motasem-notes.net/cockpit-cms-and-exiftool-exploitation-tryhackme-cmspit/).
- [Cadeia de enumeração, Finder e MongoDB](https://dev.to/wandering-geek/tryhackme-cmspit-room-walkthrough-3fae).
