# Just a VPN Login

Guia da sala [Just a VPN Login](https://tryhackme.com/room/justavpnlogin), do módulo First Shift. A investigação correlaciona um login VPN suspeito com um executável identificado como Lumma.

## 1. Investigar o IP

Abra **View Site** na sala para acessar o TryDetectThis. Na aba **URL/IP Check**, pesquise o IP mostrado no alerta. No resumo, anote o ASN e a etiqueta que descreve o serviço. A localização geográfica, sozinha, não confirma que o login pertence à funcionária.

## 2. Investigar o arquivo

Na aba **File Analysis**, pesquise o SHA-256 informado na tarefa. Leia o nome do arquivo no resumo e, em **Vendor Analysis**, filtre visualmente a linha da Microsoft para obter a assinatura. Em **File Communication Behavior**, examine os domínios contatados. Abra um dos domínios maliciosos na aba **URL/IP Check** e expanda **HTTPS Certificate Data**. Conte os nomes em `subject_alternative_name` para medir o tamanho da infraestrutura ligada ao certificado.

## 3. Correlacionar a inteligência

Em **Detections and Reports**, abra a regra YARA atribuída a `kevoreilly` no GitHub e leia a expressão após `condition:`. Na aba **Reports**, siga o relatório sobre os afiliados do Lumma. Procure no texto pelas seções sobre a colaboração iniciada em 2024, o afiliado sediado no México e o serviço AnonRDP. Associe o aluguel de VPS à sub-técnica **Acquire Infrastructure: Virtual Private Server** no [MITRE ATT&CK](https://attack.mitre.org/techniques/T1583/003/).

Envie as dez respostas na sala e confirme a indicação de conclusão.

Resposta: `THM{...}`

[Voltar ao índice First Shift](README.md)
