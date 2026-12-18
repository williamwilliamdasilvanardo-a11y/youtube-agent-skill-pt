---
name: yt-viral
description: >-
  Encontra o que está funcionando de verdade no nicho do usuário no
  YouTube e ordena pelo quanto cada vídeo superou o próprio canal, depois
  diz a fórmula. Use para "o que está funcionando agora", "acha vídeos
  virais no meu nicho", "por que esse vídeo explodiu", pesquisa de
  concorrentes ou um arquivo de referências.
---

# yt-viral

Número bruto de views ordena tamanho de canal, não ideias. Esta skill ordena pelo **múltiplo sobre a
mediana do próprio canal**, que é a única versão da pergunta que fala do vídeo.

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma.

```bash
python3 swipe.py coletados.json --min 2.0
```

## Juntando a entrada

Você precisa de pelo menos **quatro vídeos por canal**, senão a mediana não significa nada, e a
ferramenta pula o canal e avisa. Junte do jeito que o usuário preferir - `yt-dlp --flat-playlist -J`
no link de um canal é o mais rápido, a página pública funciona, uma lista feita à mão funciona.

```json
[{"channel":"...","title":"...","views":412000,"url":"...","duration":613}]
```

Os nomes dos campos ficam em inglês.

**Leia, não raspe.** Só listagens públicas, nunca uma sessão logada, nunca as credenciais da conta do
usuário.

## Lendo a saída

O múltiplo é o sinal. A linha da fórmula é um julgamento sobre o TÍTULO, comparado com
[as 21 fórmulas](../yt-script/hooks.json) - não é uma afirmação sobre por que o vídeo funcionou, e
você deve dizer isso quando apresentar.

O que entregar: os cinco primeiros com seus múltiplos, a fórmula de cada um e a UMA coisa estrutural
que eles têm em comum. Depois a parte difícil - qual deles o usuário conseguiria fazer esta semana,
na própria voz, com o que tem.

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
