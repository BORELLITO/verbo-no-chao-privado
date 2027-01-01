"""Monta tools/voz_ator_cenas.json a partir do ROTEIRO selado: o texto sai do proprio roteiro, sem mudar palavra; so a direcao de ator e escrita aqui."""
import hashlib, json, re
from pathlib import Path
R = Path(__file__).resolve().parents[2]; b = (Path(__file__).parent / "ROTEIRO.md").read_bytes()
assert hashlib.sha256(b).hexdigest() == "ae9d43d5f39a2926e7122334255ae23b6243be550dd810089170785b3c271338", "roteiro mudou: revisar e selar de novo"
BASE = ("Narrador brasileiro de documentário, homem de uns 50 anos, voz grave e quente, perto do microfone, contando a história para uma pessoa só. É um ator em cena, não um locutor: respira de verdade antes das frases, e a respiração se ouve de leve. O ritmo muda o tempo todo, com silêncios reais entre os parágrafos. Mesmo narrador do começo ao fim. Nada de tom de propaganda, nada de cadência igual em todas as frases. ")
D = {
 2: "Começa como quem abre um mapa, calmo. As peças de bronze saem pesadas, uma a uma. O desafio de Golias é duro e seco, sem gritar. Em 'Quarenta dias' a voz cansa junto com o povo. As duas últimas frases são íntimas, ditas para quem ouve.",
 3: "Tom de casa, caloroso, quase um sorriso ao falar do pai e da comida. Muda quando Golias aparece: tenso, mais rápido. A pergunta de Davi é firme e limpa. A última frase é baixa, com peso.",
 4: "Conflito de família. Eliabe fala com raiva contida, entre os dentes. 'Aquelas poucas ovelhas' repetido vem devagar, magoado. A resposta de Davi é simples, sem raiva.",
 5: "Diálogo direto com Saul. A lembrança do leão e do urso cresce em ritmo e força. 'E ele sabia por quem' é quase sussurrado. A fala final de Davi é serena, com certeza, sem gritar.",
 6: "Leve humor no peso da armadura, sem piada. 'Nunca usei isto' bem simples. Ao falar da funda, fica interessado, de quem revela um detalhe. Termina com expectativa.",
 7: "O ponto mais alto do vídeo. Golias é desprezo lento. A resposta de Davi cresce frase a frase, com reverência em 'do Senhor é a guerra'. Depois frases curtas, sem fôlego: 'E Davi correu. A mão na bolsa. Uma pedra.' Silêncio depois de 'rosto em terra'. A última frase é um alívio, bem baixa.",
 8: "Calmo, olhando para os homens que fugiram sem julgar. A pergunta é sincera. 'Davi se lembrava de Deus' é o centro: devagar, com emoção contida. Os últimos parágrafos são conversa de amigo, acolhedores, sem promessa e sem sermão.",
 9: "Curioso e leve no começo; no fim, deixa a dúvida no ar e convida com simplicidade."}
bl = {int(m[1]): m[2] for m in re.finditer(r"^## (\d)\. [^\n]*\n(.*?)(?=^## |\Z)", b.decode("utf8"), re.S | re.M)}
J = [{"id": f"DG{i}", "modelo": "gemini-3.8-flash-tts", "voz": "Enceladus", "style": BASE + D[i], "texto": "\n\n".join(l.strip() for l in bl[i].splitlines() if l.strip())} for i in range(2, 10)]
n = lambda s: re.findall(r"\w+", s)
for c in J: assert n(c["texto"]) == n(bl[int(c["id"][2:])]), c["id"]
(R / "tools/voz_ator_cenas.json").write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf8"); print(len(J), "pedidos,", sum(len(n(c["texto"])) for c in J), "palavras, texto identico ao roteiro selado")
