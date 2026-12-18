---
name: yt-chapters
description: >-
  Escreve capítulos do YouTube a partir de uma transcrição, validados
  pelas regras do próprio YouTube para que apareçam de verdade. Use para
  "adiciona capítulos", "marcações de tempo", "divide este vídeo em
  partes".
---

# yt-chapters

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma.

```bash
python3 chapters.py transcricao.srt --target 8
```

## As regras, que não são opcionais

Uma lista de capítulos que quebra qualquer uma delas simplesmente não vira capítulos - o bloco fica
parado na descrição sem fazer nada:

- A primeira entrada tem que ser **00:00**.
- Tem que haver **pelo menos três**.
- Cada uma tem que ter **pelo menos 10 segundos**.

A ferramenta confere as três e avisa quando uma lista é inválida, em vez de deixar você colar.

## Renomeie todas as linhas

O `chapters.py` encontra bem os LIMITES - ele dá nota às pausas que você realmente fez pelo quanto o
vocabulário muda de um lado para o outro. Os títulos que ele gera são as palavras do tema, e são um
rascunho. Um capítulo chamado "Thumbnails Títulos Embalagem" é um marcador provisório. Reescreva
cada um como a promessa daquele trecho, na voz do usuário, de três a cinco palavras.

Capítulos também são um diagnóstico de retenção: se um trecho não cabe num nome de cinco palavras,
ele é dois trechos ou é enrolação.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
