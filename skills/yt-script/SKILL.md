---
name: yt-script
description: >-
  Escreve o roteiro de um vídeo de YouTube a partir de uma ideia crua -
  opções de gancho com base em 21 fórmulas, com nota, e depois o roteiro
  falado completo com os momentos de retenção marcados. Use sempre que o
  usuário quiser um roteiro, um gancho, uma frase de abertura, "o que eu
  falo", "escreve meu próximo vídeo", ou estiver prestes a gravar sem ter
  os primeiros quinze segundos.
---

# yt-script

Uma ideia vira um roteiro que alguém assiste até o fim.

Escreva tudo em português do Brasil, para público brasileiro, a menos que o usuário peça outro idioma.

As ferramentas desta pasta rodam de verdade. Use-as. Não avalie o gancho no olho.

```bash
python3 hookscore.py ganchos.txt            # ordena suas opções de gancho
python3 hookscore.py --hook "uma linha"     # nota de um gancho só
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

## O formato

**Os primeiros 15 segundos são o trabalho todo.** Eles fazem três coisas ou o vídeo vaza: confirmam o
clique que o título prometeu, abrem uma pergunta que o espectador não consegue fechar e provam que a
recompensa existe.

1. **Gancho.** Escreva CINCO com base [nas 21 fórmulas](hooks.json), passe todos pelo `hookscore.py`,
   fique com os dois melhores e mostre os dois ao usuário com as notas. Nunca entregue um gancho só.
2. **A virada** (0:15-0:45). Diga o que o vídeo vai fazer, numa frase, e comece a fazer. Sem vinheta
   do canal, sem "antes de começar", sem pedido de inscrição. Essas são a causa mais comum da queda
   aos 0:30.
3. **O corpo.** Uma ideia por bloco. Marque em cada bloco o que aparece NA TELA, não só o que é dito
   - uma pessoa falando sem nada para olhar é um podcast.
4. **A recompensa.** Entregue o que o gancho prometeu, de forma explícita, e diga que está
   entregando: "esse é o prompt, está na descrição".
5. **O fechamento.** Um pedido só. Não três.

## O que entregar

- os dois melhores ganchos com o painel de notas de cada um
- o roteiro, bloco a bloco, com `[NA TELA: ...]` em todos os blocos
- a duração estimada a 150 palavras por minuto
- uma linha dizendo qual fórmula o gancho vencedor usou e por que ela combina com essa ideia

## A trava

Nada aqui publica. Esta skill escreve e você publica. Toda entrega termina num bloco que o usuário
copia, e a última linha de toda execução é a pergunta: **publica assim ou muda alguma coisa?**
