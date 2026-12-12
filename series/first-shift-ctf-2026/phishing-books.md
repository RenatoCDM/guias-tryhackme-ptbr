# Phishing Books

Guia da sala [Phishing Books](https://tryhackme.com/room/phishingbooks). O desafio liga um e-mail de phishing, um anexo HTML ofuscado e inteligência sobre o grupo responsável.

## 1. Examinar a mensagem na VM

Inicie a **Lab Machine** e abra, no desktop da VM, o arquivo `.eml` e o `EML-Analysis-Report.html`. Compare o domínio do remetente com o da destinatária, caractere por caractere. A semelhança visual é a pista da técnica de domínio. No cabeçalho de autenticação, identifique o resultado de DMARC: SPF e DKIM informam verificações, enquanto a política DMARC determina a ação do destinatário.

Anote a extensão **real** do anexo, pois o nome contém outra extensão antes dela. No relatório HTML há um vínculo de consulta pelo MD5 do arquivo anexado; use o hash do anexo, não o do `.eml`.

## 2. Analisar o anexo sem executar conteúdo suspeito fora da VM

Abra o HTML em um editor de texto na VM. As cadeias JavaScript usam sequências Unicode `\uXXXX` e texto invertido. Identifique a linha que aplica `split`, `reverse` e `join`, e reconstrua a mensagem e o primeiro destino. A técnica corresponde a **Obfuscated Files or Information** no MITRE ATT&CK.

Para observar a cadeia de redirecionamento, abra o anexo no navegador da VM com as ferramentas de desenvolvedor já abertas na aba **Network**. Faça uma primeira carga sem cache e examine `Referer` e os endereços `Location`. Um host iniciado por `xn--` usa Punycode; converta-o para conferir possíveis caracteres parecidos de outro alfabeto.

## 3. Enriquecer os indicadores

Pesquise o domínio da página de destino no **TryDetectThis** indicado pela sala. Se a URL completa não produzir resultado, pesquise somente o domínio. Siga a atribuição do ator e consulte sua página no [MITRE ATT&CK](https://attack.mitre.org/) para identificar o alvo principal. Envie as respostas e confirme o progresso da sala; ao terminar, encerre a Lab Machine.

Resposta: `THM{...}`

[Voltar ao índice First Shift](README.md)
