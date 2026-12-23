#!/usr/bin/env python3
"""Grade de 7 dias com minuto sorteado dentro das janelas (BRT). So sugestao: nao agenda nem publica.
Uso: python tools/vnc_grade_random.py 2026-12-24 [--semente N]. Mesmo horario nas 4 redes."""
import datetime as dt, random, sys
JANELAS = {"FORA DO CONTEXTO": ("11:40", "13:20"), "DORES DA VIDA": ("18:10", "19:50"), "HISTORIAS DA BIBLIA": ("20:50", "22:40")}

def grade(inicio, semente=2026, dias=7):
    rnd, saida, ult = random.Random(semente), [], {}
    for n in range(dias):
        d = inicio + dt.timedelta(days=n); linha = {}
        for q, (a, b) in JANELAS.items():
            lo, hi = (int(x[:2]) * 60 + int(x[3:]) for x in (a, b))
            while True:  # nunca na hora cheia e pelo menos 12 min de distancia do dia anterior
                m = rnd.randint(lo, hi)
                if m % 60 and abs(m - ult.get(q, -99)) >= 12: break
            ult[q] = m; linha[q] = f"{m // 60:02d}:{m % 60:02d}"
        saida.append((d, linha))
    return saida

if __name__ == "__main__":
    ini = dt.date.fromisoformat(sys.argv[1])
    sem = int(sys.argv[sys.argv.index("--semente") + 1]) if "--semente" in sys.argv else 2026
    for d, l in grade(ini, sem):
        print(d.strftime("%d/%m"), "seg ter qua qui sex sab dom".split()[d.weekday()], " | ".join(f"{q} {h}" for q, h in l.items()))
