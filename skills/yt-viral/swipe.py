#!/usr/bin/env python3
"""swipe.py - ordena vídeos coletados pelo quanto cada um superou o PRÓPRIO canal, e diz a fórmula.

    python3 swipe.py coletados.json
    python3 swipe.py coletados.json --min 2.0 --json

A entrada é uma lista que você juntou - um objeto por vídeo (os nomes dos campos ficam em inglês):

    [{"channel":"Algum Canal","title":"...","views":412000,"url":"...","duration":613}, ...]

Número bruto de views ordena tamanho de canal, não ideias. Um vídeo de 400 mil num canal de 2 milhões
de inscritos é uma terça-feira normal; um vídeo de 400 mil num canal com mediana de 30 mil é o que
vale estudar. Por isso cada vídeo recebe nota como MÚLTIPLO DA MEDIANA DO PRÓPRIO CANAL, o que
precisa de pelo menos quatro vídeos por canal para fazer sentido - a ferramenta avisa em vez de
ordenar ruído em silêncio.

A fórmula vem de skills/yt-script/hooks.json, comparada com o TÍTULO (em português ou inglês). É um
julgamento sobre as palavras na tela, não uma afirmação sobre por que o vídeo funcionou.
"""
import json, os, re, statistics, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "..", "yt-script", "hooks.json"), encoding="utf-8"))["hooks"]

def fold(t):
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))

def classify(title):
    f = fold(title)
    scored = []
    for fm in FORMULAS:
        n = sum(1 for p in fm["match"] if re.search(p, f, re.I))
        if n: scored.append((n, fm["name"]))
    scored.sort(reverse=True)
    return scored[0][1] if scored else "Sem classificação"

def br(n): return f"{n:,}".replace(",", ".")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    lo = float(a[a.index("--min") + 1]) if "--min" in a else 1.5
    files = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not files or not os.path.exists(files[0]): print(__doc__); sys.exit(1)
    rows = json.load(open(files[0], encoding="utf-8-sig"))
    if isinstance(rows, dict): rows = rows.get("videos", [])
    by = {}
    for r in rows: by.setdefault(r.get("channel", "?"), []).append(r)
    out, thin = [], []
    for ch, vids in by.items():
        views = [float(v.get("views", 0) or 0) for v in vids]
        med = statistics.median(views) if views else 0
        if len(vids) < 4:
            thin.append((ch, len(vids)))
            continue
        for v in vids:
            m = (float(v.get("views", 0) or 0) / med) if med else 0
            out.append({"channel": ch, "title": v.get("title", ""), "views": int(v.get("views", 0) or 0),
                        "median": int(med), "multiple": round(m, 2),
                        "formula": classify(v.get("title", "")), "url": v.get("url", "")})
    out = [r for r in out if r["multiple"] >= lo]
    out.sort(key=lambda r: -r["multiple"])
    if as_json:
        print(json.dumps({"outliers": out, "skipped_thin_channels": thin}, indent=1, ensure_ascii=False)); return
    print(f"\n  {len(rows)} vídeos de {len(by)} canais, fora da curva a partir de {lo}x\n")
    for r in out[:25]:
        print(f"    {r['multiple']:5.2f}x  {br(r['views']):>11}  vs {br(r['median']):>11} mediana   "
              f"{r['channel'][:22]:<22} {r['title'][:52]}")
        print(f"            {r['formula']}")
    if not out: print("    nada passou do limite - junte mais vídeos por canal ou abaixe o --min")
    if thin:
        print(f"\n  pulei {len(thin)} canal(is) com menos de 4 vídeos coletados - mediana de um ou")
        print( "  dois vídeos não é mediana: " + ", ".join(f"{c} ({n})" for c, n in thin[:6]))
    counts = {}
    for r in out: counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    if counts:
        print("\n  fórmulas entre os fora da curva")
        for f, n in sorted(counts.items(), key=lambda x: -x[1]):
            print(f"    {n:2d}x  {f}")
    print()

if __name__ == "__main__":
    main()
