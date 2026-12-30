from tools import vnc_sorteio_estoque as S


def test_nenhuma_montagem_se_repete_perto_para_os_dois_lados():
    for semente in "abcdefgh":
        fx = {5: "a", 12: "b", 13: "c", 14: "d"}; ab = list(range(6, 12)); s = {**fx, **S.sequencia("X", fx, ab, list("abcdef"), semente)}
        assert all(s.get(n) != s.get(n + d) for n in ab for d in (-3, -2, -1, 1, 2, 3) if n + d in s)


def test_vetos_e_limites_valem_no_sorteio_real():
    d = S.montar()
    for q, v in d.items():
        l = [(x["numero"], x["montagem"]) for x in v["sorteados"].values()]
        assert not [1 for n, m in l if m in S.VETO.get((q, n), {})]
        assert all([m for _, m in l].count(m) <= k for m, k in S.LIMITE[q].items())
