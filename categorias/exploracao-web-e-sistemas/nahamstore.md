# NahamStore

Guia da sala [NahamStore](https://tryhackme.com/room/nahamstore). Inicie somente a Lab Machine e use a Kali local conectada à VPN. A sala reúne falhas independentes de uma loja; as respostas e flags completas não são publicadas aqui.

## Preparação e reconhecimento

Associe `<IP>` a `nahamstore.thm` na Kali. Faça a enumeração de portas e diretórios, e teste subdomínios com o cabeçalho `Host`. Os hosts `shop`, `marketing`, `stock` e `nahamstore-2020-dev` são úteis; ao descobrir nomes terminados em `.com`, use `.thm` para o laboratório.

```bash
nmap -Pn -sT -sV -p22,80,8000 <IP>
curl -H 'Host: stock.nahamstore.thm' http://<IP>/?xml
curl -H 'Host: nahamstore-2020-dev.nahamstore.thm' 'http://<IP>/api/customers/?customer_id=<ID>'
```

No ambiente de desenvolvimento, varie `customer_id` e leia o campo `ssn` do registro solicitado. A porta 8000 expõe um painel administrativo da página de marketing; examine o efeito de editar uma página para a parte de execução de código.

## XSS e redirecionamentos

Teste os contextos antes de montar os payloads. O parâmetro `error` da página de marketing aparece no HTML; `name` de `/product` alcança o elemento `<title>`; `q` na busca entra em uma variável JavaScript e num atributo do formulário; `discount` aparece no produto; e o texto de uma devolução é incluído dentro de `<textarea>`. Feche o contexto correspondente antes de inserir um marcador benigno, como `alert(1)`. O cabeçalho `User-Agent` de uma compra pode reaparecer na página do pedido, produzindo XSS armazenado. Examine também o título H1 da página de erro.

Para redirecionamentos, teste `/?r=<URL>` e `redirect_url` no fluxo de endereços da conta. Inspecione o cabeçalho `Location` sem seguir a resposta automaticamente:

```bash
curl -i -H 'Host: nahamstore.thm' 'http://<IP>/?r=https://example.org'
```

## CSRF e IDOR

Compare os formulários de `/account/settings/email` e `/account/settings/password`. O primeiro inclui `csrf_protect`, mas a validação aceita a solicitação sem esse campo; a proteção de outro formulário usa apenas codificação Base64. Anote o URL da ação sem proteção, o nome do campo removível e a codificação observada.

O parâmetro `address_id` enviado a `/basket` aceita identificadores de outras contas. Varie o número até encontrar o endereço em Nova York e leia a primeira linha. Para pedidos, o PDF é gerado por `POST /pdf-generator` com `what=order&id=<ID>`; teste o identificador de outro pedido e a combinação com `user_id` para verificar a falha de autorização. Extraia data e hora do PDF.

## LFI, SSRF e XXE

`/product/picture/?file=` filtra sequências simples de `../`. A variante `....//` passa pelo filtro e alcança `/lfi/flag.txt` quando repetida até a raiz. Teste primeiro um arquivo de prova, depois a flag.

`POST /stockcheck` recebe `product_id` e `server`. O servidor esperado pode ser posto antes de `@`, enquanto o host real vem depois: `stock.nahamstore.thm@internal-api.nahamstore.thm`. Descubra o caminho `/orders/<ID>` da API interna e leia o campo do cartão do cliente indicado na pergunta. Requisições SSRF podem demorar; aumente o timeout e confirme a resposta do servidor antes de usar o resultado.

O host `stock` aceita XML em `POST /product/1?xml`. Uma entidade externa em `X-Token` pode ler `/flag.txt`:

```xml
<?xml version="1.0"?>
<!DOCTYPE data [<!ENTITY proof SYSTEM "file:///flag.txt">]>
<data><X-Token>&proof;</X-Token></data>
```

A segunda XXE é cega no envio de planilha XLSX por `/staff`. Abra o arquivo como ZIP, edite `xl/workbook.xml` para carregar uma DTD externa e faça a DTD exfiltrar `/flag.txt` por HTTP, de preferência codificado em Base64. Registre a requisição recebida por um servidor temporário na Kali e decodifique o valor. Não inclua a flag no arquivo de guia.

## RCE e SQLi

O painel administrativo na porta 8000 edita a página de marketing. Um pequeno trecho PHP de teste confirma execução; leia `/flag.txt` no próprio host do painel. Outra execução ocorre por injeção de comando no `id` de `POST /pdf-generator`. Use um comando inofensivo para confirmar, depois leia a segunda flag no host que processa PDFs.

`/product?id=` concatena o ID em SQL. Determine o número de colunas com `ORDER BY`, identifique a coluna exibida por `UNION SELECT` e consulte `sqli_one.flag` no banco `nahamstore`. O campo `order_number` de `POST /returns` tem uma SQLi cega: compare condições verdadeiras e falsas, ou grave uma requisição válida para `sqlmap -r`, limitando a extração à tabela `sqli_two` e coluna `flag`.

Confira as respostas de todas as tarefas até 100%, desligue a Lab Machine e remova arquivos XLSX, DTDs e capturas temporários.
