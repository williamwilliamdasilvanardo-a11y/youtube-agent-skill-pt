---
name: yt-seo
description: >-
  Escreve a descrição, as tags e o texto voltado para a busca de um vídeo
  do YouTube, mirando a busca que uma pessoa real digita. Use para
  "escreve minha descrição", "tags", "SEO", "ajuda esse vídeo a ser
  encontrado", "ninguém está achando isso".
---

# yt-seo

A busca é uma alavanca menor que a embalagem e maior do que as pessoas pensam para vídeos
atemporais. Para um vídeo pensado para o feed dos inscritos, diga isso e gaste o esforço no
`/yt-package`.

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma. As buscas que contam são as que um brasileiro digitaria, em português.

## Antes de escrever

1. Leia `~/.claude/youtube/voice.md` se existir. É o perfil de voz do usuário: como fala na câmera, as
   palavras que nunca usa, com quem está falando, o que não vai afirmar. Se não existir, peça **três
   vídeos da própria pessoa**, leia ou transcreva, deduza a voz e escreva o arquivo. Se o canal ainda
   não tiver vídeos, faça as perguntas do modelo (com quem fala, como fala, palavras que nunca usa,
   palavras que usa, o que não afirma, formato) e escreva o arquivo com as respostas. Um roteiro na
   voz errada é pior que nenhum, porque a pessoa tem que ler em voz alta.
2. Nunca invente um número, um resultado ou uma fonte. Se um dado deixaria a frase mais forte e você
   não tem, peça ou escreva a frase sem ele.

## A descrição

- **As duas primeiras linhas são as únicas que alguém lê.** Elas aparecem antes do "...mais" e são
  o trecho que aparece na busca. Diga o que o vídeo entrega, com as palavras que a pessoa teria
  digitado.
- Depois o link ou o material, se houver, para ficar visível sem precisar abrir.
- Depois os capítulos (o `/yt-chapters` escreve).
- Depois a versão longa: o que é abordado, para quem é, o que pressupõe.

## Tags, com honestidade

Tags são um sinal fraco e o próprio YouTube já disse isso. Use para desfazer ambiguidade - grafias,
nomes de ferramentas, as abreviações que as pessoas digitam de verdade - e pare. Quinze é bastante.
Um muro de tags não é estratégia, e enfiar tags sem relação vai contra as regras.

## O teste da busca

Antes de entregar, escreva as três buscas que este vídeo deveria ganhar e confira se o título e as
duas primeiras linhas da descrição têm as palavras dessas buscas. Se não tiverem, o problema é o
título, não a descrição.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
