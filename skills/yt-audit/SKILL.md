---
name: yt-audit
description: >-
  Audita um canal de YouTube de ponta a ponta - embalagem (título e
  thumbnail), constância, os primeiros quinze segundos e o que corrigir
  primeiro. Use para "audita meu canal", "por que meu canal não cresce",
  "revisa meus vídeos" ou um link de canal colado.
---

# yt-audit

Uma auditoria que lista vinte problemas é um jeito de fugir do único que importa. Esta termina em UMA
correção.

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

## O que olhar, nesta ordem

1. **Os últimos dez títulos, juntos.** Leia como uma lista, do jeito que a página do canal mostra.
   Eles prometem coisas diferentes? Passe todos pelo `../yt-package/title.py`. Um canal em que todo
   título tem o mesmo formato tem um problema de formato, não de título.
2. **As thumbnails, no tamanho do feed.** Diminua. O que sobrevive? Se três delas ficam ilegíveis
   nesse tamanho, essa é a correção e nada mais importa ainda.
3. **Os primeiros quinze segundos dos três vídeos mais recentes.** Transcreva e dê nota com
   `../yt-script/hookscore.py`. É aqui que a maioria dos canais perde.
4. **Ritmo de publicação.** Não a frequência - a CONSTÂNCIA. Seis vídeos numa semana e depois nada
   por um mês é pior que um a cada quinze dias para sempre.
5. **O formato da retenção**, se der para exportar. `/yt-retention`.

## O que entregar

- A maior correção, com nome, e o que fazer esta semana.
- Três coisas que já funcionam, para não estragar. Seja específico; "sua energia é boa" não é uma
  observação.
- O que NÃO fazer ainda, e por quê.

Nunca abra uma auditoria com um elogio que você não sente, e nunca termine com uma lista de vinte
coisas.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
