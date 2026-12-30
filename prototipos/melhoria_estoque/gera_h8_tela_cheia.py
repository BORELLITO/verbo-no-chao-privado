"""HISTORIAS 8 no formato pintura ate o fim da tela (dono, 30/12 17:19): so enquadramento; mesmas pinturas, som e voz."""
import json
p = json.load(open("contracts/arte_E46.json")); C, O = p["cenas"], p["obras"]
C["S01"]["frente"].update(y0=1120, y1=1120, z0=1.05, z1=1.1)
def macio(P, n=3):   # arredonda as quinas do contorno; pontos na borda da pintura ficam
    for _ in range(n):
        Q = []
        for a, b in zip(P, P[1:] + P[:1]):
            fa, fb = max(a) >= 1, max(b) >= 1
            Q += [a] if fa else [[.75 * a[i] + .25 * b[i] for i in (0, 1)]]
            if not fb: Q.append([.25 * a[i] + .75 * b[i] for i in (0, 1)])
        P = Q
    return [[round(x, 4), round(y, 4)] for x, y in P]
T = {(.7, .12): [.7, .137], (.84, .19): [.84, .228], (.95, .32): [.95, .36], (1, .45): [1, .485], (.2, .68): [.228, .68], (.24, .73): [.268, .73], (.15, .6): [.178, .6], (.35, .86): [.365, .86]}   # contorno rente ao pelo
C["S01"]["frente"]["perto"] = macio([T.get(tuple(q), q) for q in C["S01"]["frente"]["perto"]])
def cx(o, *v): O["E46-" + o]["caixa"] = list(v)
cx("frente", 0, .07, 1, 1); cx("palacio", 0, 0, 1, .8); cx("rei", .125, .125, .875, .7); cx("cova", .015, .02, .985, .86); cx("noite", 0, 0, 1, .82); cx("calmo", .045, .19, .955, .7); cx("riviere", 0, 0, 1, .9)
C["S10"]["pontos"][-1] = [.62, .6, 1.75]; C["S11"]["pontos"] = [[.27, .4, 1.0], [.3, .45, 1.4]]; C["S12"]["pontos"] = [[.5, .3, 1.35], [.48, .3, 1.28]]
json.dump(p, open("contracts/arte_E46.json", "w"), ensure_ascii=False, indent=1)
