# OhSINT

Sala: [OhSINT](https://tryhackme.com/room/ohsint) · Categoria: Challenge

## Investigação a partir da imagem

1. Baixe o arquivo da tarefa e rode `exiftool ARQUIVO` na Kali. O campo **Copyright** traz um apelido; anote também as coordenadas GPS, mas não presuma que elas correspondem à residência da pessoa.
2. Pesquise o apelido entre fontes públicas e compare os perfis antes de atribuí-los à mesma pessoa. A foto de perfil em X/Twitter responde à primeira pergunta. O perfil do GitHub indica a cidade e publica o e-mail pessoal.
3. A postagem da conta no X/Twitter inclui o BSSID de uma rede sem fio. Consulte esse identificador no WiGLE para obter o SSID. Diferencie BSSID (identificador do ponto de acesso) de SSID (nome da rede).
4. O blog WordPress ligado ao mesmo apelido menciona a viagem de férias. Inspecione o código-fonte da página, inclusive texto oculto por CSS, para localizar a senha da última pergunta. Não tente usá-la para entrar em outros serviços.
5. Compare cada evidência à pergunta correspondente antes do envio. A atualização da sala em fevereiro de 2024 alterou parte do desafio, então guias antigos podem ter respostas desatualizadas.

## Validação desta execução

O apelido e as coordenadas foram observados diretamente no EXIF da imagem fornecida. Os dados restantes foram conferidos com o [guia de Kevin Ovitz](https://kevinovitz.github.io/TryHackMe_Writeups/ohsint/ohsint/) e o [relato de Aditya Samarth](https://medium.com/@aditya.samarth/ohsint-tryhackme-writeup-0c41caa3499c). Todas as sete respostas foram aceitas na conta CheaterExposed: **100% e 210 pontos**. Esta sala não precisou de Lab Machine nem de AttackBox. O guia omite respostas completas.
