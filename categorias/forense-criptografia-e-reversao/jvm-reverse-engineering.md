# JVM Reverse Engineering

[Sala na TryHackMe](https://tryhackme.com/room/jvmreverseengineering) · Challenge · bytecode Java, `javap`, ASM e ofuscação

As tarefas usam arquivos `.class` e `.jar` para download; não é preciso iniciar máquina de laboratório. Trabalhe na Kali local com um JDK, um decompilador Java e, para as amostras mais difíceis, ASM ou Java Deobfuscator. Remova as cópias dos arquivos quando concluir a análise.

## Pilha e estrutura de classe

Na primeira tarefa, simule cada instrução da JVM em uma tabela: `LDC` empilha, `SWAP` troca os dois valores superiores, `POP` descarta o topo e `INEG` troca o sinal do inteiro. Consulte a lista de opcodes para achar a operação XOR de valores `long` e use `javap -help` para a opção de saída detalhada.

Descompile a classe da segunda tarefa com `javap -v -p Main.class`. O atributo `SourceFile` fornece o nome do fonte; o campo `super_class` está no formato interno com barras `/`. Para a variável local do slot 1, percorra o bytecode na ordem dos saltos e anote cada `istore_1` até o `return`.

## Senhas e ofuscação

Na terceira tarefa, `javap -c -v -p` expõe a comparação com uma constante. Nas seguintes, o literal deixa de aparecer diretamente: use um decompilador para localizar o método que monta a string e replique apenas essa transformação em um programa pequeno. Para o JAR com ofuscação avançada, observe as chamadas de descriptografia e os blocos que verificam o ambiente. ASM permite instrumentar ou substituir métodos para registrar valores intermediários; o Java Deobfuscator oferece transformadores que podem servir de ponto de partida. Na última amostra, combine decompilação parcial com análise direta de bytecode quando o decompilador falhar.

Valide cada candidato executando o programa original em ambiente isolado. Envie as senhas à sala sem registrá-las neste guia.

## Referências complementares

- [Especificação dos opcodes JVM](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-6.html).
- [Análise por tarefa](https://siunam321.github.io/ctf/tryhackme/JVM-Reverse-Engineering/).
