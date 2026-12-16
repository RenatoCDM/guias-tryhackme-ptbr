# Forensics

[Sala na TryHackMe](https://tryhackme.com/room/forensics) · Challenge · Volatility e análise de memória Windows

## Preparar a imagem

Baixe `victim.zip` da Task 1 e extraia `victim.raw` na Kali local. Confira o MD5 do arquivo **descompactado** com o valor mostrado na sala antes da análise. A sala não exige iniciar Lab Machine.

```bash
unzip victim.zip
md5sum victim.raw
```

## Sistema, processos e diretórios

Use Volatility 3 para identificar o sistema operacional e enumerar processos. Encontre o PID de `SearchIndexer.exe` na lista. A última pasta acessada é obtida dos ShellBags; se o plugin não estiver disponível na instalação atual do Volatility 3, use Volatility 2 com o perfil Windows que `imageinfo` indicar.

```bash
vol -f victim.raw windows.info
vol -f victim.raw windows.pslist
volatility -f victim.raw imageinfo
volatility -f victim.raw --profile=<PERFIL> shellbags
```

Para as perguntas da Task 2, compare as conexões e portas em `windows.netscan`; a resposta pede `protocolo:porta`. Depois, examine `windows.malfind` e anote os três PIDs com regiões VAD executáveis suspeitas, na ordem solicitada pela pergunta.

```bash
vol -f victim.raw windows.netscan
vol -f victim.raw windows.malfind
```

## Extrair indicadores

Faça dump da memória dos processos suspeitos com `windows.memmap --pid <PID> --dump`. Pesquise strings ASCII e Unicode para os domínios e IPs parcialmente mascarados na Task 3. Antes de concluir que uma string é indicador, confira o contexto do processo e a repetição em outras regiões. Para a última pergunta, examine as variáveis de ambiente do PID indicado na sala.

```bash
vol -f victim.raw windows.memmap --pid <PID> --dump
strings -a pid.<PID>.dmp | less
strings -a -el pid.<PID>.dmp | less
vol -f victim.raw windows.envars --pid <PID>
```

Envie os valores completos, sem aspas, confirme os 100% e apague o ZIP e os dumps temporários após encerrar a análise.

## Referência complementar

- [Análise de Forensics por z3f1r0](https://z3f1r0.github.io/posts/forensics/) — cobre os plugins de Volatility usados em cada tarefa.
