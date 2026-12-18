# YouTube agent skill, em português

Tradução e adaptação para português do Brasil do pacote
[youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill), de Jake Schincariol
(licença MIT, mantida em [`LICENSE`](LICENSE)).

Onze skills do Claude para cuidar de um canal do YouTube. Os comandos continuam com os mesmos nomes
(`/yt-script`, `/yt-package`...), mas as instruções estão em português, as entregas saem em
português do Brasil e as ferramentas em Python entendem textos em português e em inglês.

**Nada é publicado sem você.** Estas skills escrevem. Você publica.

## O que mudou em relação ao original

- Todas as instruções (`SKILL.md`), as 21 fórmulas de gancho (`hooks.json`) e o modelo de voz
  (`templates/voice.md`) estão em português.
- As ferramentas reconhecem palavras em português: "você", "por que", "nunca", "todo mundo diz",
  muletas como "tipo", "né" e "então", e assim por diante. Acento é opcional. Os padrões em inglês
  continuam lá, então textos em inglês recebem a mesma nota do original.
- `retention.py` também lê CSV com ponto e vírgula e números com vírgula decimal.
- Se o canal ainda não tem vídeos, as skills fazem as perguntas do modelo de voz em vez de pedir
  três vídeos.

**Atenção:** a nota do `hookscore.py` foi calibrada pelo autor original com ganchos em inglês. As
palavras em português foram acrescentadas como equivalentes e não foram calibradas com vídeos em
português. Use a nota como um alerta, não como uma previsão.

## Instalação

Como plugin, no Claude Code:

```
/plugin install youtube-agent --marketplace williamwilliamdasilvanardo-a11y/youtube-agent-skill-pt
```

Ou copiando as skills:

```bash
git clone https://github.com/williamwilliamdasilvanardo-a11y/youtube-agent-skill-pt.git
cp -r youtube-agent-skill-pt/skills/yt-* ~/.claude/skills/
```

Depois preencha [`templates/voice.md`](templates/voice.md) e salve em `~/.claude/youtube/voice.md`.

## As onze

| comando | o que faz |
| --- | --- |
| `/yt-script` | Uma ideia vira roteiro. Cinco ganchos com base em [21 fórmulas](skills/yt-script/hooks.json), com nota, e depois o roteiro falado com os momentos de retenção marcados. |
| `/yt-package` | Título e thumbnail como um par, conferidos quanto a corte, repetição e palavras vagas. |
| `/yt-edit` | Uma transcrição vira uma lista de cortes: silêncios, muletas e regravações, com tempo. |
| `/yt-comment` | Os comentários separados em quatro pilhas e respostas na sua voz. Diz qual fixar. |
| `/yt-plan` | Uma semana que cabe nas horas que você tem. Uma âncora, um vídeo barato, três Shorts. |
| `/yt-viral` | O que está funcionando no seu nicho, ordenado pelo múltiplo sobre a mediana de cada canal. |
| `/yt-retention` | A exportação de retenção lida direito: vazamento do gancho, quedas, deslize e o que mudar. |
| `/yt-shorts` | Os Shorts que já estão dentro de um vídeo longo, com uma primeira frase nova para cada. |
| `/yt-seo` | A descrição, as tags que valem a pena e as três buscas que o vídeo deveria ganhar. |
| `/yt-chapters` | Capítulos a partir de uma transcrição, validados pelas regras do YouTube. |
| `/yt-audit` | O canal inteiro, terminando em UMA correção em vez de vinte. |

## As seis ferramentas

Todas rodam num Python 3 sem nada instalado além dele.

```bash
python3 skills/yt-script/hookscore.py --hook "uma linha"        # painel de 5 notas do gancho
python3 skills/yt-package/title.py --title "..." --thumb "..."  # confere título + thumbnail
python3 skills/yt-edit/deadair.py transcricao.srt               # lista de cortes
python3 skills/yt-chapters/chapters.py transcricao.srt          # capítulos validados
python3 skills/yt-retention/retention.py retencao.csv           # onde as pessoas saíram, e por quê
python3 skills/yt-viral/swipe.py coletados.json --min 2.0       # vídeos fora da curva
```

## Licença

MIT, a mesma do original.
