#!/usr/bin/env python3
"""deadair.py - uma lista de cortes (EDL) a partir de uma transcrição com marcação de tempo.

    python3 deadair.py transcricao.srt            # ou .vtt, ou .json do whisper
    python3 deadair.py transcricao.srt --floor 0.35 --json

Encontra três coisas e mostra os cortes como uma lista para você aplicar, na ordem do vídeo:
  SILÊNCIO   pausas entre falas maiores que o limite (--floor, em segundos)
  MULETA     trechos que são só muleta ("é...", "tipo", "então", "né", "um", "so yeah")
  REPETIÇÃO  uma frase recomeçada - a segunda tentativa da mesma abertura

Entende português e inglês.

O QUE ISTO NÃO FAZ. Não corta o arquivo. Mostra uma lista de cortes, o total que seria removido e a
duração em que você chegaria, e você aplica no editor que usar. Nada aqui mexe na mídia.
"""
import json, os, re, sys, unicodedata

# comparado com fold(texto): minúsculas e sem acento
FILLER_ONLY = re.compile(r"^[\s,.!?-]*((um+|uh+|er+|ah+|so|okay|ok|right|yeah|like|anyway|basically|"
                         r"actually|you know|i mean|let me see|hold on|"
                         r"e+h*|hum+|hm+|ne|entao|tipo assim|tipo|ta|beleza|enfim|bom|basicamente|"
                         r"na verdade|sabe|deixa eu ver|perai|calma|pois e|e isso)[\s,.!?-]*)+$", re.I)

def fold(t):
    """Minúsculas e sem acento: 'Então' -> 'entao'."""
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))

def is_filler(t): return bool(FILLER_ONLY.match(fold(t)))

def parse_ts(s):
    s = s.strip().replace(",", ".")
    p = s.split(":")
    return int(p[0]) * 3600 + int(p[1]) * 60 + float(p[2]) if len(p) == 3 else int(p[0]) * 60 + float(p[1])

def load(path):
    raw = open(path, encoding="utf-8-sig", errors="replace").read()
    if path.endswith(".json"):
        d = json.loads(raw)
        segs = d.get("segments", []) if isinstance(d, dict) else d
        return [(float(s["start"]), float(s["end"]), (s.get("text") or "").strip()) for s in segs]
    cues, cur = [], None
    for line in raw.splitlines():
        m = re.match(r"\s*(\d[\d:.,]+)\s*-->\s*(\d[\d:.,]+)", line)
        if m:
            cur = [parse_ts(m.group(1)), parse_ts(m.group(2)), []]
            cues.append(cur)
        elif cur is not None and line.strip() and not line.strip().isdigit():
            cur[2].append(line.strip())
    return [(a, b, " ".join(t)) for a, b, t in cues if t]

def norm(t): return re.sub(r"[^a-z ]", "", fold(t)).split()

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    floor = float(a[a.index("--floor") + 1]) if "--floor" in a else 0.45
    a = [x for x in a if not x.startswith("--") and not re.match(r"^[\d.]+$", x)]
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    cues = load(a[0])
    if not cues: print("nenhum trecho encontrado - isto é um srt, vtt ou json do whisper?"); sys.exit(1)
    dur = cues[-1][1]
    cuts = []
    for i, (s, e, t) in enumerate(cues):
        if is_filler(t):
            cuts.append({"kind": "MULETA", "start": s, "end": e, "why": t.strip()[:48]})
        if i:
            gap = s - cues[i - 1][1]
            if gap > floor:
                keep = floor / 2
                cuts.append({"kind": "SILÊNCIO", "start": round(cues[i - 1][1] + keep, 3),
                             "end": round(s - keep, 3), "why": f"pausa de {gap:.2f}s"})
        # Um recomeço é comparado com o último trecho que foi FALA de verdade. Comparar com o trecho
        # literalmente anterior perde toda regravação que tem um "é..." entre as duas tentativas, que
        # é a maioria delas.
        if t.strip() and not is_filler(t):
            j = i - 1
            while j >= 0 and (is_filler(cues[j][2]) or not cues[j][2].strip()): j -= 1
            if j >= 0:
                a1, b1 = norm(cues[j][2])[:5], norm(t)[:5]
                if len(a1) >= 3 and a1 == b1:
                    cuts.append({"kind": "REPETIÇÃO", "start": cues[j][0], "end": cues[j][1],
                                 "why": f'recomeço de "{" ".join(a1)}"'})
    cuts = [c for c in cuts if c["end"] > c["start"]]
    cuts.sort(key=lambda c: c["start"])
    removed = sum(c["end"] - c["start"] for c in cuts)
    if as_json:
        print(json.dumps({"source": a[0], "duration": dur, "cuts": cuts,
                          "removed": round(removed, 3), "out": round(dur - removed, 3)},
                         indent=1, ensure_ascii=False)); return
    print(f"\n  {a[0]}   {dur:.2f}s de entrada, {len(cues)} trechos, limite de silêncio {floor}s\n")
    for c in cuts:
        print(f"    {c['kind']:<10} {c['start']:8.2f} -> {c['end']:8.2f}   {c['end']-c['start']:5.2f}s   {c['why']}")
    print(f"\n  {len(cuts)} cortes, {removed:.2f}s removidos, {dur - removed:.2f}s no final "
          f"({removed / dur * 100:.1f}% mais curto)\n")

if __name__ == "__main__":
    main()
