# Crack The Hash Level 2

Guia da sala [Crack The Hash Level 2](https://tryhackme.com/room/crackthehashlevel2). As tarefas 1 a 5 ensinam identificação de hashes e criação de listas; a tarefa 6 apresenta nove senhas a recuperar. Use John the Ripper, Hashcat e Python na Kali local. Inicie apenas a Lab Machine para ler o **Password Advisor** no IP da sala. O guia não publica as senhas recuperadas.

## Tarefas de preparação

- **Hash identification:** compare comprimento e sintaxe dos hashes com a saída do Haiti. Um hash de 320 bits leva a um algoritmo menos comum que SHA-256. O exemplo de Keccak-256 pede os códigos de Hashcat e John, não o texto do hash.
- **Wordlists:** em `wordlistctl`, a opção `-l` usa arquivos locais. A lista RockYou descomprimida fica em `/usr/share/wordlists/passwords/rockyou.txt`; `wordlistctl list -g usernames` mostra os nomes da categoria.
- **Rules:** crie uma regra local de John para acrescentar dois dígitos a cada entrada da lista `10k-most-common.txt`. Teste os candidatos com `john --wordlist=<LISTA> --rules=<REGRA> --stdout` antes de atacar o SHA-1 da tarefa.
- **Custom wordlists:** a mutação de raças de cães alterna maiúsculas e troca `s` por `$`. Para o exemplo de CeWL, a palavra solicitada é a última do arquivo gerado, não a última palavra exibida no terminal. O TTPassGen demonstra a combinação de PINs e letras, mas a lista completa ultrapassa 1 GB; gere candidatos em fluxo ou use uma busca direcionada ao formato do hash.

## Nove conselhos do Password Advisor

Abra `http://<IP>/advice/1.html` até `/advice/9.html` para entender o contexto antes de escolher o algoritmo e a lista. Confirme cada candidato calculando o hash localmente ou com `john --show` antes de submetê-lo.

| Conselho | Tipo e origem dos candidatos | Transformação |
| --- | --- | --- |
| 1 | MD5; lista de nomes masculinos em inglês | Inicial maiúscula, quatro dígitos e um símbolo ao final. |
| 2 | MD5; lista de nomes femininos em inglês | Inicial maiúscula, dois dígitos e um símbolo ao final. |
| 3 | MD5; cidades do México | Remova espaços e aplique substituições leet, como `a` por `@` e `o` por `0`. |
| 4 | SHA-1; nome completo do personagem da página | Teste todas as combinações de maiúsculas e minúsculas. |
| 5 | MD5; letra de música da cantora citada | Inverta a frase candidata, preservando espaços e maiúsculas. |
| 6 | MD5; número telefônico de Sint Maarten | Prefixo internacional `+1721`, seguido dos sete dígitos locais. |
| 7 | SHA3-512; dicionário RockYou | Teste a lista sem mutação; diferencie SHA3-512 de SHA-512. |
| 8 | BLAKE2b-512; palavras da página indicada pelo conselho | Repita cada palavra duas a cinco vezes e compare o digest. |
| 9 | SHA-512 crypt (`$6$`); RockYou | Forneça o hash completo, incluindo o sal, a John ou Hashcat. |

Exemplos de comandos, substituindo o caminho e o hash da tarefa:

```bash
printf '%s\n' '<HASH>' > hash.txt
john --format=raw-md5 --wordlist=<LISTA> --rules=<REGRA> hash.txt
john --show --format=raw-md5 hash.txt
hashcat -m 17600 -a 0 hash.txt /usr/share/wordlists/rockyou.txt
```

Para conferir um candidato com Python sem uma ferramenta de cracking:

```python
import hashlib
print(hashlib.md5('<CANDIDATO>'.encode()).hexdigest())
print(hashlib.sha1('<CANDIDATO>'.encode()).hexdigest())
print(hashlib.sha3_512('<CANDIDATO>'.encode()).hexdigest())
```

Na tarefa 5, uma lista com dez mil PINs e mais de dezoito mil sufixos cria mais de 180 milhões de combinações. Antes de escrever esse arquivo inteiro, examine a máscara pedida e gere somente candidatos compatíveis. Responda às sete tarefas, confirme **Correct Answer** em todas as questões e encerre a Lab Machine após a conclusão em 100%.
