#!/usr/bin/env python3
"""title.py - confere o par título + thumbnail de um vídeo do YouTube antes de publicar.

    python3 title.py --title "..." --thumb "A IA CUIDOU"
    python3 title.py titulos.txt           # um por linha, em ordem
    python3 title.py --title "..." --json

O par é a unidade, não o título. Um título que repete o texto da thumbnail desperdiça metade da área
de clique, e esse é o erro mais comum que isto confere.

Tamanho: o YouTube corta por volta de 60 caracteres na busca do computador e por volta de 40 no feed
inicial do celular. Os dois limites aparecem porque são falhas diferentes - o corte no computador
perde o final, o do celular pode perder o assunto.

Entende português e inglês. Acento é opcional.
"""
import json, re, sys, os, unicodedata

DESKTOP, MOBILE, HARD = 60, 40, 100
# sem acento, porque são comparadas com fold(texto)
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","ultimate","best","powerful",
         "secret","revolutionary","mindblowing","epic","perfect","complete","everything",
         "incrivel","incriveis","insano","insana","louco","louca","enorme","gigante","definitivo",
         "definitiva","melhor","poderoso","poderosa","segredo","segredos","revolucionario","epico",
         "epica","perfeito","perfeita","completo","completa","tudo","surreal","absurdo","bizarro",
         "inacreditavel","chocante"}
STOP = {"the","a","an","of","for","to","in","on","and","or","is","are","with","your","you","my","i",
        "this","that","it","how","what","why",
        "o","os","as","um","uma","de","do","da","dos","das","para","pra","em","no","na","nos","nas",
        "e","ou","com","seu","sua","seus","suas","voce","meu","minha","eu","este","esta","esse",
        "essa","isso","isto","como","que","por","porque","qual"}

def fold(t):
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))

def words(t): return re.findall(r"[a-z0-9']+", fold(t))

def check(title, thumb=None):
    t = title.strip()
    n = len(t)
    issues, good = [], []
    if n > HARD: issues.append(("tamanho", f"{n} caracteres - o limite do YouTube é {HARD}"))
    elif n > DESKTOP: issues.append(("tamanho", f"{n} caracteres - a busca no computador corta perto de {DESKTOP}"))
    else: good.append(f"{n} caracteres, dentro do corte de {DESKTOP} do computador")
    if n > MOBILE:
        head = t[:MOBILE].rsplit(" ", 1)[0]
        issues.append(("celular", f'o feed do celular mostra mais ou menos "{head}..." - confira se o assunto sobrevive'))
    caps = [w for w in t.split() if len(w) > 2 and w.isupper()]
    if len(caps) > 2: issues.append(("gritando", f"{len(caps)} palavras em maiúsculas - duas é o limite antes de parecer spam"))
    elif caps: good.append(f"{len(caps)} palavra{'s' if len(caps) > 1 else ''} em maiúsculas para dar ênfase")
    v = [w for w in words(t) if w in VAGUE]
    if v: issues.append(("vago", f"{', '.join(sorted(set(v)))} - troque por um número, um nome ou uma data"))
    nums = re.findall(r"\d[\d,.]*%?", t)
    if nums: good.append(f"tem um dado concreto ({', '.join(nums[:3])})")
    else: issues.append(("sem-numero", "sem número, data ou nome - a correção isolada mais confiável"))
    if t.endswith("?"): good.append("pergunta aberta no título")
    front = [w for w in words(t)[:3] if w not in STOP]
    if not front: issues.append(("comeco", "as três primeiras palavras são só enchimento - traga o assunto para a frente"))
    if thumb:
        tw, hw = set(words(t)) - STOP, set(words(thumb)) - STOP
        shared = tw & hw
        if shared:
            issues.append(("repete", f"a thumbnail repete o título em {', '.join(sorted(shared))} - "
                                     "a thumbnail deve dizer o que o título não diz"))
        else:
            good.append("thumbnail e título usam palavras diferentes")
        if len(words(thumb)) > 4:
            issues.append(("thumb-longa", f"{len(words(thumb))} palavras na thumbnail - três é o limite no tamanho do feed"))
    score = max(0, min(100, 100 - 14 * len(issues) + 4 * len(good)))
    return {"title": t, "chars": n, "score": score, "issues": issues, "good": good}

def show(r):
    print(f'\n  "{r["title"]}"')
    print(f"  {r['chars']} caracteres   nota {r['score']}/100")
    for k, m in r["issues"]: print(f"    x  {k:<12} {m}")
    for m in r["good"]:      print(f"    ok              {m}")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    thumb = a[a.index("--thumb") + 1] if "--thumb" in a else None
    if "--title" in a:
        rows = [check(a[a.index("--title") + 1], thumb)]
    elif a and os.path.exists(a[0]):
        rows = [check(l, thumb) for l in open(a[0], encoding="utf-8-sig").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1)
    rows.sort(key=lambda r: -r["score"])
    if as_json: print(json.dumps(rows, indent=1, ensure_ascii=False)); return
    for r in rows: show(r)
    print()

if __name__ == "__main__":
    main()
