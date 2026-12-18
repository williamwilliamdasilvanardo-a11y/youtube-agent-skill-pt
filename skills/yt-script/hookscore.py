#!/usr/bin/env python3
"""hookscore.py - dá nota a um gancho de YouTube antes de você gastar um take com ele.

Cinco propriedades, de 0 a 100 cada, e um veredito que é 60% a média e 40% a mais fraca. O peso do
elo mais fraco é proposital: um gancho com quatro propriedades fortes e uma morta é um gancho que
vaza justamente na morta, e a média esconde isso.

    python3 hookscore.py ganchos.txt          # um gancho por linha, em ordem
    python3 hookscore.py --hook "uma linha"   # nota de um gancho só
    python3 hookscore.py --json ganchos.txt   # saída para máquina

Entende português e inglês. Acento é opcional: "voce" e "você" contam igual.

O QUE ISTO CONSEGUE E NÃO CONSEGUE DIZER. O painel original foi calibrado com 74 ganchos reais de
vídeos curtos em inglês (os primeiros 15 segundos das legendas automáticas, os 8 com mais e os 8 com
menos views de cinco canais): separa bem ganchos propositalmente ruins de ganchos reais, e quase não
separa os acertos de um criador dos erros dele mesmo. As palavras em português foram acrescentadas
como equivalentes das inglesas e não foram calibradas com vídeos em português. Nota baixa é motivo
para olhar de novo; nota alta nunca é promessa.
"""
import json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json"), encoding="utf-8"))["hooks"]

def fold(t):
    """Minúsculas e sem acento: 'Você' -> 'voce', 'Por quê' -> 'por que'."""
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))

# Todas as listas abaixo estão sem acento, porque são comparadas com fold(texto).
FILLER = {"basically","actually","literally","just","really","very","so","kind","sort","like",
          "guys","hey","welcome","today","video","subscribe","channel",
          "basicamente","literalmente","realmente","muito","tipo","entao","ne","galera","pessoal",
          "oi","ola","bem","vindos","vindo","hoje","inscreva","inscrevam","canal"}
VAGUE = {"amazing","incredible","insane","crazy","huge","massive","game","changer","secret",
         "powerful","ultimate","best","revolutionary","mind","blowing","unbelievable",
         "incrivel","incriveis","insano","insana","louco","louca","loucura","enorme","enormes",
         "gigante","gigantesco","segredo","segredos","poderoso","poderosa","definitivo","definitiva",
         "melhor","melhores","revolucionario","revolucionaria","inacreditavel","surreal","absurdo",
         "bizarro","epico","epica","chocante"}
CONCRETE = re.compile(r"\b(\d[\d,.]*\s?(%|k|m|x|s|m|h)?|\$\d|r\$\s?\d|\d+\s?(second|minute|hour|day|week|month|year"
                      r"|segundo|minuto|hora|dia|semana|mes|meses|ano)s?)\b", re.I)
YOU = re.compile(r"\b(you|your|you're|youre|yourself|voce|voces|vc|vcs|seu|sua|seus|suas|te|tu|contigo)\b", re.I)
STAKE = re.compile(r"\b(lose|lost|wasting|waste|quit|fail|broke|cost|risk|before|stop|never|die|dying|dead"
                   r"|perder|perde|perdeu|perdendo|perdido|perdida|desperdicar|desperdicando|desperdicio"
                   r"|desistir|desistiu|desiste|falhar|falhou|falha|quebrou|falido|falida|custo|custa|custou"
                   r"|risco|antes|pare|parar|nunca|morrer|morreu|morrendo|morto|morta|mortos|mortas)\b", re.I)
CURIOSITY = re.compile(r"\b(why|how|what|which|until|before|but|nobody|almost|except|reason|actually"
                       r"|por que|como|o que|qual|quais|ate|antes|mas|ninguem|quase|exceto|motivo|razao"
                       r"|na verdade)\b", re.I)
# um gancho que se responde sozinho não deixa pergunta aberta
CLOSED = re.compile(r"\b(because|so that|which means|porque|pois|ou seja|o que significa|o que quer dizer)\b", re.I)

def words(t): return re.findall(r"[\w'%$.]+", fold(t))

def specificity(t):
    w = words(t)
    if not w: return 0
    nums = len(CONCRETE.findall(fold(t)))
    vague = sum(1 for x in w if x in VAGUE)
    filler = sum(1 for x in w if x in FILLER)
    s = 34 + nums * 22 - vague * 16 - filler * 5
    # nomes próprios fora do começo da frase contam como coisas com nome
    s += min(18, 6 * sum(1 for x in t.split()[1:] if x[:1].isupper()))
    return max(0, min(100, s))

def address(t):
    f = fold(t)
    n = len(YOU.findall(f))
    first = 30 if YOU.search(" ".join(f.split()[:6])) else 0
    return max(0, min(100, 26 + n * 20 + first))

def stakes(t):
    f = fold(t)
    n = len(STAKE.findall(f))
    return max(0, min(100, 22 + n * 26 + (14 if CONCRETE.search(f) else 0)))

def curiosity(t):
    f = fold(t)
    n = len(CURIOSITY.findall(f))
    q = 18 if t.strip().endswith("?") else 0
    closed = -18 if CLOSED.search(f) else 0
    return max(0, min(100, 24 + n * 17 + q + closed))

def brevity(t):
    n = len(words(t))
    if n == 0: return 0
    # de 9 a 24 palavras é a faixa em que um gancho falado cabe em 10 segundos a ~150 palavras/min
    if 9 <= n <= 24: return 100
    if n < 9:  return max(30, 100 - (9 - n) * 11)
    return max(10, 100 - (n - 24) * 7)

PROPS = [("ESPECIFICIDADE", specificity), ("FALA DIRETA", address), ("RISCO", stakes),
         ("CURIOSIDADE", curiosity), ("BREVIDADE", brevity)]

def classify(t):
    f = fold(t)
    best, hits = None, 0
    for fm in FORMULAS:
        n = sum(1 for p in fm["match"] if re.search(p, f, re.I))
        if n > hits: best, hits = fm, n
    return (best["name"] if best else "Sem classificação"), hits

def score(t):
    parts = {n: fn(t) for n, fn in PROPS}
    vals = list(parts.values())
    verdict = round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals))
    name, hits = classify(t)
    return parts, verdict, name, hits

def band(v): return "FORTE" if v >= 72 else "RAZOÁVEL" if v >= 55 else "FRACO"

FIX = {
 "ESPECIFICIDADE": "troque um adjetivo por um número, um nome ou uma data",
 "FALA DIRETA": "diga 'você' nas seis primeiras palavras",
 "RISCO": "diga o que custa para a pessoa continuar fazendo do jeito de agora",
 "CURIOSIDADE": "corte a metade da frase que já se responde sozinha",
 "BREVIDADE": "de 9 a 24 palavras. Leia em voz alta e pare onde o fôlego acaba",
}

def report(t, parts, verdict, name, hits):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {k:<15} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'VEREDITO':<15} {verdict:3d}  {band(verdict)}")
    if hits:
        print(f"    fórmula         {name}  ({hits} {'padrão encontrado' if hits == 1 else 'padrões encontrados'})")
    else:
        print(f"    fórmula         {name}  (nenhuma fórmula bateu - isso costuma ser um resumo, não um gancho)")
    low = min(parts, key=parts.get)
    print(f"    mais fraca      {low} - {FIX[low]}")

def main():
    a = sys.argv[1:]
    as_json = "--json" in a
    a = [x for x in a if x != "--json"]
    if "--hook" in a:
        lines = [a[a.index("--hook") + 1]]
    elif a and os.path.exists(a[0]):
        lines = [l for l in open(a[0], encoding="utf-8-sig").read().splitlines() if l.strip()]
    else:
        print(__doc__); sys.exit(1 if not a else 0)
    out = []
    for t in lines:
        parts, verdict, name, hits = score(t)
        out.append({"hook": t.strip(), "properties": parts, "verdict": verdict,
                    "band": band(verdict), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["verdict"])
    if as_json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out],
                         indent=1, ensure_ascii=False)); return
    for r in out:
        report(r["hook"], r["properties"], r["verdict"], r["formula"], r["matched"])
    if len(out) > 1:
        print(f"\n  vencedor: {out[0]['hook'].strip()}  ({out[0]['verdict']}, {out[0]['band']})\n")

if __name__ == "__main__":
    main()
