---
name: yt-retention
description: >-
  Lê a exportação de retenção de público do YouTube Studio e encontra onde
  os espectadores realmente saem, depois diz o que mudar. Use para "por
  que as pessoas param de assistir", "minha retenção está ruim", um
  gráfico ou CSV de retenção colado, ou "arruma meu ritmo".
---

# yt-retention

O gráfico de retenção é o único retorno honesto que o YouTube dá. Quase ninguém exporta.

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma.

```bash
python3 retention.py retencao.csv --duration 600
python3 retention.py retencao.csv --transcript transcricao.srt
```

Pegando o arquivo: Studio -> um vídeo -> Estatísticas -> Engajamento -> o gráfico de retenção do
público -> o ícone de download. Os nomes dos menus podem variar um pouco. A ferramenta aceita CSV
com vírgula ou ponto e vírgula, e números com vírgula ou ponto decimal.

## Três problemas diferentes

- **VAZAMENTO DO GANCHO** - o que se perde nos primeiros 30 segundos. Menos de 25% é saudável. É
  sempre a primeira coisa a corrigir, e é sempre o roteiro dos primeiros quinze segundos, nunca a
  edição.
- **QUEDAS** - descidas íngremes únicas. Uma queda é um momento: uma mudança de assunto sem aviso,
  uma leitura de patrocínio, uma preparação longa demais. Com `--transcript` a ferramenta mostra o
  que estava sendo dito ali, e é isso que torna o relatório útil em vez de só interessante.
- **DESLIZE** - a perda constante pelo meio. Um deslize plano é ritmo. A solução é cortar, não
  reescrever.

## O que entregar

Diga o maior vazamento e uma mudança para ele. Não uma lista de cinco. Depois, só se pedirem, o
resto. E se o vazamento do gancho estiver saudável e o deslize for plano, diga que o vídeo está bom
e que o problema é a embalagem - mande para o `/yt-package`.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
