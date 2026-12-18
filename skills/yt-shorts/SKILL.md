---
name: yt-shorts
description: >-
  Encontra os Shorts escondidos dentro de um vídeo longo e escreve cada
  um, usando a transcrição para escolher momentos que se sustentam
  sozinhos. Use para "corta isso em shorts", "faz cortes", "reaproveita
  este vídeo", "o que eu corto".
---

# yt-shorts

Um Short tirado de um vídeo longo não é um trecho do melhor momento. É um momento que **sobrevive sem
o vídeo em volta**, e esse conjunto é bem menor.

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma.

## Escolhendo

Leia a transcrição e encontre trechos de 20 a 55 segundos em que as três coisas são verdade:

1. Começa num pensamento completo. Se a primeira frase precisa do minuto anterior, não é um Short.
2. Tem uma virada - uma afirmação, e depois algo que complica ou prova.
3. Termina numa frase, não num fim arrastado.

Ordene os candidatos e mostre ao usuário os cinco melhores com o tempo e a primeira frase, para que
dê para recusar um sem ler a transcrição inteira.

## Escrevendo cada um

- **Uma primeira frase NOVA.** A frase do vídeo longo pressupõe um contexto que este espectador não
  tem. Escreva a substituta e passe pelo `../yt-script/hookscore.py`.
- **Texto na tela nos dois primeiros segundos**, com palavras diferentes da frase falada.
- **Um ponto de loop**: o que a última frase prepara para que a primeira responda.
- Nota de enquadramento vertical - o que é cortado de um quadro 16:9 e se isso importa.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
