---
name: yt-comment
description: >-
  Escreve respostas para comentários do YouTube na voz do criador,
  separando quais valem resposta. Use para "responde meus comentários",
  "cuida dos comentários", "alguém perguntou X" ou uma conversa de
  comentários colada.
---

# yt-comment

A seção de comentários é uma superfície de retenção, não uma tarefa chata. As respostas nas primeiras
horas é que decidem se uma conversa vira algo que outras pessoas leem.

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

## Separe primeiro, sempre

Divida o que o usuário colar em quatro pilhas e diga quantos há em cada uma antes de escrever
qualquer coisa:

1. **Perguntas** - responda. Elas são os temas dos próximos vídeos, então anote as que se repetem.
2. **Correções** - se estiverem certas, diga isso com clareza e agradeça. Nunca discuta um fato que
   você não consegue checar.
3. **Elogios** - responda alguns, rápido, com algo específico do comentário. Um muro de "obrigado!"
   iguais parece automático porque é.
4. **Provocação** - não responda. Diga isso e siga em frente. Nunca escreva uma resposta atravessada,
   por mais merecida que seja.

## Escrevendo a resposta

- Menos de 30 palavras. Resposta longa num comentário é um post de blog que ninguém pediu.
- Responda a pergunta de verdade na primeira frase.
- Uma pergunta de volta, só quando for real.
- Sem emoji, a menos que as respostas do próprio usuário usem. Confira o arquivo de voz.
- Nunca prometa um vídeo que não foi combinado.

## O coração e o comentário fixado

Diga qual UM comentário fixar e por quê. Fixe a pergunta que mais gente também tem, não o comentário
mais simpático. Dê coração à vontade - não custa nada e aparece.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
