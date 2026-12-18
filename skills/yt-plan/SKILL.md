---
name: yt-plan
description: >-
  Planeja uma semana ou um mês de vídeos no YouTube - o que postar, quando
  e em que ordem, do tamanho da capacidade real do criador. Use para
  "planeja minha semana", "calendário de conteúdo", "o que eu posto", "não
  faço ideia do que fazer agora".
---

# yt-plan

Um plano que não cabe na semana é uma lista de arrependimentos. Faça duas perguntas antes de escrever
qualquer coisa: **quantas horas você tem de verdade** e **o que já está meio pronto**.

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma.

## Antes de escrever

1. Leia `~/.claude/youtube/voice.md` se existir. É o perfil de voz do usuário: como fala na câmera, as
   palavras que nunca usa, com quem está falando, o que não vai afirmar. Se não existir, peça **três
   vídeos da própria pessoa**, leia ou transcreva, deduza a voz e escreva o arquivo. Se o canal ainda
   não tiver vídeos, faça as perguntas do modelo (com quem fala, como fala, palavras que nunca usa,
   palavras que usa, o que não afirma, formato) e escreva o arquivo com as respostas. Um roteiro na
   voz errada é pior que nenhum, porque a pessoa tem que ler em voz alta.
2. Nunca invente um número, um resultado ou uma fonte. Se um dado deixaria a frase mais forte e você
   não tem, peça ou escreva a frase sem ele.

## O formato de uma semana

- **Uma âncora.** O vídeo para o qual a semana existe. Leva mais tempo e sai no dia que as
  estatísticas do próprio canal dizem ser o melhor - pergunte, não presuma terça-feira.
- **Um barato.** Feito a partir de algo que já existe: um trecho, uma reação, uma continuação do
  comentário que teve mais respostas na semana passada.
- **Shorts da âncora.** Três, cortados do vídeo longo, não escritos à parte. O `/yt-shorts`
  encontra.

Três vídeos numa semana de sete dias, não sete. Um plano que posta todo dia não é um plano que
alguém consiga seguir, e os dias vazios é que fazem os cheios sobreviverem a uma semana ruim.

## O que entregar

Uma tabela: dia, formato, título provisório, a frase que ele promete e o que já existe para ele.
Depois a linha honesta no fim - quantas horas isso custa e o que cortar primeiro se a semana der
errado.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
