---
name: yt-edit
description: >-
  Transforma a transcrição de uma gravação bruta numa lista de cortes -
  silêncios, muletas e regravações, com marcação de tempo. Use para "edita
  isso", "corta os espaços mortos", "deixa esse vídeo mais enxuto", "eu
  enrolei", ou qualquer pedido para encurtar uma gravação a partir da
  transcrição.
---

# yt-edit

Uma lista de cortes a partir de uma transcrição com marcação de tempo. Ela mostra os cortes. Você
aplica.

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma.

```bash
python3 deadair.py transcricao.srt              # srt, vtt ou json do whisper
python3 deadair.py transcricao.srt --floor 0.35 --json
```

Ainda sem transcrição? Peça uma, ou gere uma antes - `whisper`, `faster-whisper` ou a legenda
automática que o YouTube gera num envio não listado funcionam. Não chute os tempos.

## O que ela encontra

- **SILÊNCIO** - pausas maiores que o limite, cortadas pelo MEIO para que os dois lados mantenham uma
  respiração. Cortar colado na fala é o que faz um take enxugado soar ofegante.
- **MULETA** - trechos que são só "é...", "tipo", "então", "né", "basicamente" (ou "um", "so yeah"
  em inglês).
- **REPETIÇÃO** - uma frase recomeçada. Comparada com o último trecho que foi fala de verdade, não
  com o trecho literalmente anterior, porque a maioria das regravações tem um "é..." entre as duas
  tentativas.

## O que ela não faz

Não mexe na mídia. Não tem opinião sobre suas imagens de apoio. Um corte de 40% no relatório é um
corte de 40% da FALA, e se o vídeo tem uma demonstração longa sem fala esse número está errado -
compare o relatório com a gravação antes de confiar na duração final.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
