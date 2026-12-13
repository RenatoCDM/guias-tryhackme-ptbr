# Squid Game

Guia da sala [Squid Game](https://tryhackme.com/room/squidgameroom). O desafio reúne cinco documentos maliciosos e pede análise estática de macros, scripts e shellcode. Inicie somente a Lab Machine para obter os arquivos em `~/Desktop/maldocs`; use a Kali local com VPN para analisar as cópias. Não abra os documentos em um editor com macros habilitadas.

## Preparação

Copie `attacker1.doc` a `attacker5.doc` para um diretório de trabalho isolado e registre os hashes SHA-256. Se a máquina do laboratório oferecer apenas a área de trabalho remota, um servidor HTTP temporário dentro dela permite transferir os arquivos para a Kali:

```bash
cd ~/Desktop/maldocs
python3 -m http.server 8000
```

Na Kali, baixe cada arquivo com `curl -O http://<IP_DA_LAB>:8000/attackerN.doc`. Encerre o servidor ao terminar. Ferramentas úteis: `file`, `strings`, `exiftool`, `olevba`, `oledump.py`, `xxd` e `scdbg`.

## Atacantes 1 a 4

Comece por metadados e strings. `exiftool` mostra campos como autor, assunto, legenda e horários. `olevba -a` identifica macros e indicadores; `olevba -c` exibe o código. Compare módulos e formulários com `oledump.py arquivo.doc`, pois um payload pode estar em um stream OLE separado do módulo VBA.

Para o primeiro documento, siga a rotina `AutoExec` e as funções chamadas por ela. Separe as partes de URL, nome de arquivo e caminho de destino antes de remontar o comando. Os metadados fornecem outra parte das perguntas.

No segundo, confira tanto as macros quanto os objetos de formulário. Strings de URLs, DLL e caminhos podem estar fragmentadas ou codificadas; anote qual stream contém cada uma e decodifique sem executar o código. No terceiro e no quarto, acompanhe a sequência de download: identificador do objeto HTTP, utilitário de sistema acionado, arquivo salvo, diretório e URL. Verifique a grafia exata dos artefatos na saída decodificada.

## Atacante 5: camadas de PowerShell

O último documento usa uma propriedade de formulário como armazenamento de um comando codificado. Inspecione os streams com:

```bash
python3 oledump.py attacker5.doc
python3 oledump.py -s <STREAM> -S attacker5.doc
olevba -c attacker5.doc
```

Localize a string longa de Base64 invocada por `powershell -encodedcommand`. Decodifique-a como UTF-16LE. A camada seguinte contém `FromBase64String(...)` e compressão Gzip; extraia o argumento, decodifique Base64 e descomprima com `gzip.decompress`. O script resultante indica uma operação XOR decimal aplicada a outro bloco Base64. Gere o shellcode em um arquivo binário, sem executá-lo:

```python
import base64
import gzip

camada = base64.b64decode(VALOR_BASE64).decode('utf-16le')
script = gzip.decompress(base64.b64decode(BLOCO_GZIP)).decode()
shellcode = bytes(b ^ CHAVE_XOR for b in base64.b64decode(BLOCO_SHELLCODE))
open('shellcode.bin', 'wb').write(shellcode)
```

Substitua os marcadores pelos valores extraídos do próprio documento. `strings -a shellcode.bin` revela IP, agente HTTP e caminho de requisição. Para a porta, observe o valor imediato passado à rotina de conexão; lembre-se da ordem de bytes de rede. Para as duas primeiras APIs, use um emulador como `scdbg -f shellcode.bin -s -1`, ou resolva os hashes de função do stager e confira a ordem das chamadas. A legenda está nos metadados do documento.

## Conferência

Responda na ordem dos cinco atacantes. Use os formatos exibidos nos campos para revisar pontuação, maiúsculas e caminhos. O guia omite respostas completas, IPs, domínios e valores do shellcode. Confirme 100% na sala, encerre a Lab Machine e apague as cópias locais quando não forem mais necessárias.
