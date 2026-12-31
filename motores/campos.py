"""Todo campo escrito num plano tem de ser LIDO pelo motor. Campo desconhecido = erro, para ninguem ajustar um parametro que nao faz nada.
Defeito que motivou (24/12/2026): `capa_motor.y` do FORA estava no plano e a capa gravava 430 por cima.
A lista e conferida contra o codigo em tests/test_motores_campos.py: campo listado que nenhum arquivo do motor le derruba o teste."""
INFO = {"url", "lic", "fonte", "titulo", "autor", "pagina", "id_fonte", "sha256"}   # ficha de direitos da obra
TOPO = {"episode", "motor", "quadro", "variacao", "obras", "cenas", "capa", "capa_motor", "repete"}   # repete: motivo da imagem que volta (lido pela trava)
_P = {"e", "em", "sai", "de", "x", "y", "rot", "z", "id", "estacao"}
CAMPOS = {
    "fora_mesa": {
        "topo": TOPO | {"paleta", "montagem", "estacoes", "versiculo", "frase_final"}, "obra": INFO | {"caixa", "apagar", "limiar", "gama"},
        "cena": {"estacao", "camera", "elementos", "sem_legenda"}, "camera": {"zoom", "giro", "foco", "vai", "geral"}, "capa_motor": {"x", "y", "w", "dx", "caixa", "rot", "modelo", "fotos"},
        "elemento": {"recorte": _P | {"obra", "w", "caixa", "limiar", "apagar", "gama", "desce"}, "foto": _P | {"obra", "w", "caixa", "gama", "desce", "som", "som_sai", "pedacos"}, "tela": {"e", "obra", "caixa", "gama"}, "quebra": {"e", "em", "x", "y", "alt", "fs", "cena", "apos", "linhas", "marca", "marca_em", "ref", "estacao"}, "tira": _P | {"texto", "dx", "fs", "cor", "desce", "som", "som_sai"},
                     "pagina": _P | {"fs", "alt", "cena", "apos", "linhas", "marca", "marca_em", "ref", "ref_em"}, "caneta": {"e", "forma", "alvo", "caixa", "de", "ate", "em", "dur", "sai", "detalhe", "estacao"}, "etiqueta": _P | {"texto"}, "estampa": _P | {"obra", "w", "forca", "ponto", "caixa"}}},
    "dores_luz": {
        "topo": TOPO | {"luz", "amanhecer_dur", "montagem", "vitral", "pessoa"}, "obra": INFO | {"caixa", "gama", "claro"}, "capa_motor": {"cena", "ajuste", "modelo", "desloca"},
        "vitral": {"forma", "colunas", "linhas"}, "pessoa": {"obra", "caixa", "contorno", "silhueta", "macio", "base_pessoa", "gama", "claro", "centro", "tela", "larg"}, "vai": {"em", "ponto", "zoom", "z1", "tela", "abre", "brilho", "dur"},
        "cena": {"obra", "tipo", "verso", "entra", "em", "aceso", "caixa", "gama", "claro", "margem", "limiar", "apagar", "perto", "silhueta", "macio", "prof", "fonte", "corte", "halo", "base", "larg", "ponto", "x", "x1", "y", "cx", "cy", "dx", "dy", "z0", "z1", "recuo", "raios", "contraluz", "rumo", "fora", "aberta", "sem_pessoa", "zoom", "tela", "abre", "brilho", "vai", "grupo", "vao", "dobradica", "folha", "contorno", "base_pessoa", "centro"}},
    "historias_pintura": {
        "topo": TOPO | {"passagem", "passagem_em", "selo_ate", "montagem"}, "obra": INFO | {"caixa", "luz"}, "capa_motor": {"cena", "ajuste", "linhas", "modelo"},
        "cena": {"obra", "tipo", "em", "aceso", "titulo", "corpo", "pontos", "suave", "saida", "frente", "foco", "fogo", "galo", "galo_vol", "harpa", "verso", "caixa", "sx", "sy", "grupo", "painel", "olho", "cortina", "cenario", "onda"}}}   # grupo: cenas seguidas dentro da MESMA obra (lido pela trava de repeticao)


def ignorados(p):
    """Campos do plano que o motor nao le."""
    c = CAMPOS.get(p.get("motor")); e = []
    if not c: return e
    def ver(onde, d, ok): e.extend(f"{onde}: campo {k!r} nao e lido pelo motor (erro de digitacao ou parametro sem efeito)" for k in sorted(set(d) - ok))
    ver("plano", p, set(c["topo"]) | {"tela_cheia"}); ver("capa_motor", p.get("capa_motor") or {}, c["capa_motor"])
    for k in ("vitral", "pessoa"):
        if k in c: ver(k, p.get(k) or {}, c[k])
    for k, o in p.get("obras", {}).items(): ver(f"obra {k}", o, c["obra"])
    for s, x in p.get("cenas", {}).items():
        ver(s, x, c["cena"])
        if "camera" in c: ver(f"{s} camera", x.get("camera") or {}, c["camera"])
        if "vai" in c: [ver(f"{s} vai", v, c["vai"]) for v in x.get("vai") or []]
        for q in x.get("elementos", []): ver(f"{s} {q.get('e')}", q, c["elemento"].get(q.get("e"), set(q)))
    return e
