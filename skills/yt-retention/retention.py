#!/usr/bin/env python3
"""retention.py - lê a exportação de retenção de público do YouTube Studio e encontra os vazamentos.

    python3 retention.py retencao.csv
    python3 retention.py retencao.csv --duration 600                 # duração do vídeo em segundos
    python3 retention.py retencao.csv --transcript transcricao.srt   # diz o que era falado em cada queda
    python3 retention.py retencao.csv --json

Pegue o arquivo no Studio: um vídeo -> Estatísticas -> Engajamento -> o gráfico de retenção do
público -> o ícone de download. Duas colunas: uma posição (porcentagem ou segundos) e a porcentagem
que ainda está assistindo. Aceita CSV com vírgula ou ponto e vírgula, e números com vírgula decimal
("45,3") ou ponto decimal ("45.3").

Mostra três coisas, porque são três problemas diferentes com três soluções diferentes:
  VAZAMENTO DO GANCHO   o que você perdeu nos primeiros 30 segundos
  QUEDAS                descidas íngremes únicas - um momento específico em que as pessoas saíram
  DESLIZE               a perda constante pelo meio, que é plano e lento

Com --transcript mostra o que você estava falando em cada queda, que é a única versão deste
relatório em que dá para agir sem ficar procurando no vídeo.
"""
import csv, io, json, os, re, sys

def num(c):
    c = c.strip().replace("%", "").replace("\u00a0", "").replace(" ", "")
    if not c: return None
    if "," in c and "." in c:
        # o último separador é o decimal: 1.234,5 ou 1,234.5
        c = c.replace(".", "").replace(",", ".") if c.rfind(",") > c.rfind(".") else c.replace(",", "")
    elif "," in c:
        # só vírgula: é decimal (45,3), a menos que pareça milhar (1,234 ou 12,345,678)
        c = c.replace(",", "") if re.fullmatch(r"\d{1,3}(,\d{3})+", c) else c.replace(",", ".")
    try: return float(c)
    except ValueError: return None

def load_csv(path):
    text = open(path, encoding="utf-8-sig", errors="replace").read()
    try: dialect = csv.Sniffer().sniff(text[:4096], delimiters=",;\t")
    except csv.Error: dialect = csv.excel
    rows = []
    for r in csv.reader(io.StringIO(text), dialect):
        vals = [n for n in (num(c) for c in r) if n is not None]
        if len(vals) >= 2: rows.append((vals[0], vals[1]))
    return rows

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    tr = a[a.index("--transcript") + 1] if "--transcript" in a else None
    dur = float(a[a.index("--duration") + 1]) if "--duration" in a else None
    files = [x for x in a if not x.startswith("--") and x != tr and not re.match(r"^[\d.]+$", x)]
    if not files or not os.path.exists(files[0]): print(__doc__); sys.exit(1)
    rows = load_csv(files[0])
    if len(rows) < 8: print("não consegui ler pelo menos 8 pontos desse csv"); sys.exit(1)
    xs = [r[0] for r in rows]; ys = [r[1] for r in rows]
    pct_axis = max(xs) <= 100.5
    def at(x): return (x / 100.0 * dur) if (pct_axis and dur) else x
    start = ys[0] or 100.0
    # GANCHO: os primeiros 30 segundos, ou os primeiros 10% quando o eixo é porcentagem e não há duração
    cutoff = 30.0 if not pct_axis else (30.0 / dur * 100 if dur else 10.0)
    hook_end = min((y for x, y in rows if x <= cutoff), default=start)
    hook_leak = start - hook_end
    drops = []
    for i in range(1, len(rows)):
        d = ys[i - 1] - ys[i]
        span = xs[i] - xs[i - 1] or 1
        drops.append((d / span, xs[i - 1], xs[i], d))
    drops.sort(reverse=True)
    cliffs = [{"from": round(a1, 2), "to": round(b1, 2), "lost": round(d, 2),
               "at_seconds": round(at(a1), 1) if (not pct_axis or dur) else None}
              for _, a1, b1, d in drops[:5] if d > 0.8]
    mid = [r[0] for r in drops if r[1] > cutoff]
    slide = sum(mid) / len(mid) if mid else 0
    said = {}
    if tr and os.path.exists(tr):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yt-edit"))
        from deadair import load as load_cues
        cues = load_cues(tr)
        for c in cliffs:
            if c["at_seconds"] is None: continue
            t = c["at_seconds"]
            near = [q[2] for q in cues if q[0] <= t + 4 and q[1] >= t - 4]
            said[str(c["from"])] = " ".join(near)[:140]
    out = {"points": len(rows), "start": start, "hook_leak": round(hook_leak, 2),
           "end": ys[-1], "cliffs": cliffs, "slide_per_unit": round(slide, 3), "said": said}
    if as_json: print(json.dumps(out, indent=1, ensure_ascii=False)); return
    print(f"\n  {files[0]}   {len(rows)} pontos   {ys[0]:.1f}% -> {ys[-1]:.1f}%\n")
    verdict = "saudável" if hook_leak < 25 else "vazando" if hook_leak < 40 else "grave"
    print(f"  VAZAMENTO DO GANCHO   {hook_leak:.1f}% perdidos na abertura   [{verdict}]")
    print( "                        menos de 25 é saudável. Corrija a primeira frase antes de qualquer outra coisa.\n")
    print( "  QUEDAS                os momentos em que as pessoas realmente saíram")
    for c in cliffs:
        where = f"{c['at_seconds']:.0f}s" if c["at_seconds"] is not None else f"{c['from']}%"
        print(f"    -{c['lost']:5.1f}%  em {where:>8}" + (f"   \"{said.get(str(c['from']),'')}\"" if said else ""))
    if not cliffs: print("    nenhuma mais íngreme que 0,8% - a perda é toda deslize, não momentos")
    print(f"\n  DESLIZE               {slide:.3f}% por unidade no meio")
    print( "                        deslize plano é ritmo, não conteúdo. Corte o meio, não reescreva.\n")

if __name__ == "__main__":
    main()
