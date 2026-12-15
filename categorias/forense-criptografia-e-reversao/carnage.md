# Carnage

Guia da sala [Carnage](https://tryhackme.com/room/c2carnage). O objetivo é reconstruir uma cadeia de infecção usando o arquivo `carnage.pcap`, em `Desktop/Analysis` da Lab Machine. Analise o tráfego com Wireshark ou copie o PCAP para a Kali local e use `tshark`. Não abra os domínios nem os IPs encontrados: eles pertencem a uma captura de atividade maliciosa. Este guia mostra o caminho de análise sem fornecer as respostas prontas.

## Preparação

1. Inicie a Lab Machine e abra `carnage.pcap` no Wireshark.
2. Em **View → Time Display Format**, selecione **UTC Date and Time of Day**. Essa configuração evita diferenças de fuso nas duas perguntas de horário.
3. Veja **Statistics → Protocol Hierarchy** e **Statistics → Conversations** para identificar os protocolos e os pares de IP predominantes.

## Entrega do arquivo malicioso

Use o filtro `http.request.method == "GET"`. A primeira requisição ao servidor malicioso revela o horário, o nome do ZIP no caminho da URL e o domínio no campo `Host`. Selecione o fluxo e use **Follow → HTTP Stream**. No corpo da resposta, procure a assinatura `PK` do ZIP e o nome do documento Office contido nele; não é necessário salvar ou executar o arquivo.

No cabeçalho da resposta HTTP, compare `Server` e `X-Powered-By`. A pergunta sobre a versão espera o valor completo do segundo campo, inclusive o prefixo do produto. Confirme que você está olhando a resposta do download, não uma resposta de outro servidor.

## Domínios, TLS e C2

Restrinja o período aos segundos imediatamente após o download e examine consultas DNS e mensagens **TLS Client Hello**:

```text
dns && frame.time >= "2021-09-24 16:45:11" && frame.time <= "2021-09-24 16:45:30"
tls.handshake.type == 1 && frame.time >= "2021-09-24 16:45:11" && frame.time <= "2021-09-24 16:45:30"
```

Agrupe os três domínios de download na ordem pedida. Abra o certificado apresentado pelo primeiro domínio e leia o emissor (**Issuer**) para identificar a autoridade certificadora; a resposta pede apenas o nome da organização.

Filtre `http.request.method == "GET"` e examine **Statistics → Conversations → IPv4**. Compare os destinos externos que recebem tráfego repetido, depois confira os IPs candidatos na aba **Community** do VirusTotal, conforme a tarefa. Para cada servidor Cobalt Strike confirmado, use `dns.a == <IP>` ou as relações históricas do VirusTotal para associar o domínio. No primeiro fluxo, leia também o cabeçalho HTTP `Host`: ele pode apontar para um nome de cobertura diferente do domínio associado ao IP.

## Tráfego após a infecção

Filtre `http.request.method == "POST"` e siga o primeiro fluxo suspeito. Anote o domínio do `Host`, os primeiros onze caracteres enviados pelo cliente e o tamanho do primeiro pacote na coluna **Length** do Wireshark. Leia o cabeçalho `Server` da resposta por inteiro, mantendo espaços, parênteses e a grafia exata das versões.

Para achar a consulta à API de IP público, procure DNS do host da vítima que contenha `api`:

```text
dns && frame contains "api"
```

Identifique o serviço de verificação de IP pela consulta e copie o horário UTC do pacote DNS. Por fim, filtre `smtp.req.parameter contains "FROM"` para localizar o primeiro remetente `MAIL FROM`; filtre `smtp` isoladamente e leia a contagem de pacotes exibida pelo Wireshark.

Envie cada resultado na ordem da sala, respeitando um intervalo de alguns segundos entre submissões para evitar o limite de velocidade. Confira **Correct Answer** em todas as perguntas e a conclusão em 100%. Encerre a Lab Machine ao terminar.
