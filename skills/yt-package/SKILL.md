---
name: yt-package
description: >-
  Escreve e confere o título e a thumbnail de um vídeo do YouTube como um
  par, checando corte do texto, repetição e palavras vagas antes de
  publicar. Use para "ideias de título", "como eu chamo isso", "texto da
  thumbnail", "meu CTR está ruim", embalagem, ou qualquer pedido para
  renomear ou reembalar um vídeo que já existe.
---

# yt-package

O título e a thumbnail são UMA unidade. Escrever os dois separados é o motivo de a maioria das
embalagens falhar: a thumbnail repete o título e metade da área de clique diz a mesma coisa duas
vezes.

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma.

```bash
python3 title.py --title "..." --thumb "A IA CUIDOU"
python3 title.py titulos.txt         # um por linha, em ordem
```

## Antes de escrever

1. Leia `~/.claude/youtube/voice.md` se existir. É o perfil de voz do usuário: como fala na câmera, as
   palavras que nunca usa, com quem está falando, o que não vai afirmar. Se não existir, peça **três
   vídeos da própria pessoa**, leia ou transcreva, deduza a voz e escreva o arquivo. Se o canal ainda
   não tiver vídeos, faça as perguntas do modelo (com quem fala, como fala, palavras que nunca usa,
   palavras que usa, o que não afirma, formato) e escreva o arquivo com as respostas. Um roteiro na
   voz errada é pior que nenhum, porque a pessoa tem que ler em voz alta.
2. Nunca invente um número, um resultado ou uma fonte. Se um dado deixaria a frase mais forte e você
   não tem, peça ou escreva a frase sem ele.

## Regras que a ferramenta aplica, e por quê

- **60 caracteres** é onde a busca no computador corta, **40** é o feed inicial no celular. Os dois
  aparecem porque falham de jeitos diferentes: o corte no computador perde o final, o corte no
  celular pode perder o assunto.
- **A thumbnail não pode repetir o título.** Palavras diferentes, mesma promessa.
- **No máximo três palavras na thumbnail.** No tamanho do feed, uma quarta palavra vira uma mancha
  cinza.
- **Um número, um nome ou uma data** ganha de qualquer adjetivo que você tenha.
- **Duas palavras em maiúsculas é o limite** antes de o título parecer spam.

## Escreva dez, fique com dois

Gere dez títulos, passe todos pelo `title.py` e mostre ao usuário os três melhores com as notas e o
problema específico de cada um. Para o vencedor, escreva o briefing da thumbnail: a expressão, o
enquadramento, as três palavras e o que o fundo precisa fazer para manter o contraste no tamanho do
feed.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
