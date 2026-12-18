#!/usr/bin/env python3
"""chapters.py - capítulos do YouTube a partir de uma transcrição com marcação de tempo.

    python3 chapters.py transcricao.srt            # ou .vtt / .json do whisper
    python3 chapters.py transcricao.srt --target 8 --json

Mostra um bloco para colar direto na descrição do vídeo. As regras do próprio YouTube são conferidas
aqui em vez de presumidas: a lista tem que começar em 00:00, precisa de pelo menos três entradas e
cada capítulo precisa ter pelo menos 10 segundos. Um bloco que quebra qualquer uma delas simplesmente
não vira capítulos, por isso isto confere em vez de confiar.

Os limites saem das pausas - as que você realmente fez entre um assunto e outro - com nota pelo
tamanho da pausa e pelo quanto o vocabulário muda de um lado para o outro. É um primeiro rascunho
para você renomear, não um resumidor. Entende português e inglês.
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yt-edit"))
from deadair import load, parse_ts, fold  # noqa: E402  (mesmo leitor, uma implementação só)

# palavras ignoradas (sem acento, porque são comparadas com fold(palavra))
STOP = set("the a an of for to in on and or is are was were be been with this that it as at by from "
           "you your i my we our they them he she but so if then than there here what which who how "
           "when where why not no yes do does did just really very like about into over out up down "
           "can could will would should have has had get got make made go going went one two".split())
STOP |= set("para pela pelo pelas pelos como mais isso isto esse essa este esta esses essas estes estas "
            "aqui ali quando onde porque entao muito muita muitos muitas tambem ainda pode podem poder "
            "sobre depois antes agora assim tipo coisa coisas voce voces gente nosso nossa nossos nossas "
            "dele dela deles delas eles elas numa todo toda todos todas cada mesmo mesma sempre nunca "
            "algum alguma alguns algumas outro outra outros outras qual quais fazer feito faz temos tinha "
            "teve tenho vamos estao estava estavam entre desse dessa deste desta nesse nessa neste nesta "
            "olha sabe tudo nada porem pois quem sera seria seriam eram foram aquele aquela aquilo "
            "minha meus minhas seus suas mesmos video videos aqueles aquelas daqui tava ficar fica".split())

def keywords(text):
    return {w for w in re.findall(r"[^\W\d_]{4,}", text.lower()) if fold(w) not in STOP}

def mmss(t):
    t = int(t); h, m, s = t // 3600, (t % 3600) // 60, t % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    target = int(a[a.index("--target") + 1]) if "--target" in a else 7
    a = [x for x in a if not x.startswith("--") and not x.isdigit()]
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    cues = load(a[0])
    if len(cues) < 6: print("poucos trechos para dividir em capítulos"); sys.exit(1)
    dur = cues[-1][1]
    cand = []
    for i in range(1, len(cues)):
        gap = cues[i][0] - cues[i - 1][1]
        before = " ".join(c[2] for c in cues[max(0, i - 12):i])
        after = " ".join(c[2] for c in cues[i:i + 12])
        kb, ka = keywords(before), keywords(after)
        shift = 1 - (len(kb & ka) / len(kb | ka)) if (kb | ka) else 0
        cand.append((gap * 1.6 + shift * 3.2, cues[i][0], i))
    cand.sort(reverse=True)
    picked, MIN = [0.0], 10.0
    for _, t, i in cand:
        if len(picked) >= target: break
        if all(abs(t - p) >= MIN for p in picked) and dur - t >= MIN:
            picked.append(t)
    picked.sort()
    chapters = []
    for n, t in enumerate(picked):
        end = picked[n + 1] if n + 1 < len(picked) else dur
        text = " ".join(c[2] for c in cues if c[0] >= t and c[1] <= end)
        kw = [w for w in keywords(text)]
        kw.sort(key=lambda w: -text.lower().count(w))
        title = " ".join(w.capitalize() for w in kw[:3]) or "Trecho"
        chapters.append({"start": round(t, 2), "label": mmss(t), "draft_title": title,
                         "seconds": round(end - t, 2)})
    ok = len(chapters) >= 3 and chapters[0]["start"] == 0 and all(c["seconds"] >= MIN for c in chapters)
    if as_json:
        print(json.dumps({"valid": ok, "chapters": chapters}, indent=1, ensure_ascii=False)); return
    print()
    for c in chapters: print(f"  {c['label']} {c['draft_title']}")
    print(f"\n  {len(chapters)} capítulos"
          f"{'' if ok else '  -- INVÁLIDO: o YouTube exige 3 ou mais, a primeira em 00:00 e no mínimo 10s cada'}")
    print("  Renomeie todas as linhas antes de colar. Estas são as palavras do tema, não as suas.\n")

if __name__ == "__main__":
    main()
