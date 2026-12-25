"""Conferencia tecnica do video final, por maquina. ERRO reprova; AVISO pede olho. Nao substitui assistir.
  python tools/vnc_conferir.py <video.mp4> <legenda.srt> [folha.jpg]"""
import json, re, subprocess, sys
from pathlib import Path
DUR = (58.0, 75.0)   # folga sobre 62-72 s do roteiro: o final pode variar


def _bin():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def _ff(*a): return subprocess.run([_bin(), "-hide_banner", "-nostats", *a], capture_output=True, text=True, errors="ignore").stderr


def _s(t): h, m, s = t.replace(",", ".").split(":"); return int(h) * 3600 + int(m) * 60 + float(s)


def legendas(srt):
    return [(_s(a), _s(b), t.strip().split("\n")) for a, b, t in re.findall(r"([\d:,]+) --> ([\d:,]+)\s*\n(.*?)(?=\n\s*\n|\Z)", srt.replace("\r", ""), re.S)]


def medir(v):
    e = _ff("-i", v, "-vf", "blackdetect=d=0.4:pix_th=0.06,freezedetect=n=-60dB:d=2.5", "-an", "-f", "null", "-")
    # o cabecalho diz a duracao mesmo num arquivo cortado: conta o que foi decodificado de verdade, imagem e som
    lido = lambda faixa: max([int(x) / 1e6 for x in re.findall(r"out_time_us=(\d+)", subprocess.run([_bin(), "-v", "error", "-nostats", "-progress", "pipe:1", "-i", str(v), "-map", f"0:{faixa}:0", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True, errors="ignore").stdout)] or [0])
    d = re.search(r"Duration: ([\d:.]+)", e); vd = re.search(r"Video: (\w+).*?(yuv\w+).*?, (\d{3,4})x(\d{3,4})", e); fps = re.search(r"([\d.]+) fps", e); au = re.search(r"Audio: (\w+)", e)
    return {"dur": round(_s(d.group(1)), 2) if d else 0, "codec": vd and vd.group(1), "pix": vd and vd.group(2), "tam": [int(vd.group(3)), int(vd.group(4))] if vd else None, "fps": fps and float(fps.group(1)), "audio": au and au.group(1),
            "lido_imagem": round(lido("v"), 2), "lido_som": round(lido("a"), 2), "corrompido": len(re.findall(r"Invalid data|partial file|Error (?:submitting|while decoding)|error while decoding", e)), "preto": [[float(a), float(b)] for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)], "parado": [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", e)]}


def abertura(v):
    """Quanto a tela muda no comeco (0 a 255, media por ponto, em 0,3 s): [maior no 1o meio segundo, maior ate 2,6 s]. Dono, 25/12/2026: no TikTok a maioria saia aos 2 s."""
    import numpy as np
    b = subprocess.run([_bin(), "-v", "error", "-t", "3.2", "-i", str(v), "-vf", "fps=10,scale=108:192:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(b[:len(b) // 20736 * 20736], np.uint8).reshape(-1, 192, 108).astype(float); d = [float(np.abs(a[i] - a[i - 3]).mean()) for i in range(3, len(a))]
    return [round(max(d[:3]), 1), round(max(d[:24]), 1)] if len(d) >= 3 else None


def avaliar(m, leg):
    er, av = [], []
    ab = m.get("abertura")
    if ab and ab[0] < 3: av.append(f"abertura parada no primeiro meio segundo ({ab[0]}, minimo 3): dar camera ou titulo desde o quadro 0")
    if ab and ab[1] < 14: av.append(f"nada forte muda na tela ate 2,6 s ({ab[1]}, referencia 14; FORA 20 aprovado = 55): trocar a imagem perto de 2 s")
    if m["tam"] != [1080, 1920]: er.append(f"tamanho {m['tam']}, esperado 1080x1920")
    if m["codec"] != "h264" or m["pix"] != "yuv420p": er.append(f"formato {m['codec']}/{m['pix']}, esperado h264/yuv420p")
    if not m["audio"]: er.append("sem audio")
    if not DUR[0] <= m["dur"] <= DUR[1]: er.append(f"duracao {m['dur']} s fora de {DUR[0]:.0f}-{DUR[1]:.0f} s")
    for k, n in (("lido_imagem", "imagem"), ("lido_som", "som")):
        if m.get(k, m["dur"]) < m["dur"] - .5: er.append(f"arquivo cortado: {n} so ate {m[k]} s de {m['dur']} s")
    if m.get("corrompido"): er.append(f"arquivo corrompido: {m['corrompido']} erro(s) ao decodificar")
    if not leg: er.append("legenda vazia")
    for i, (a, b, t) in enumerate(leg):
        if b <= a or b > m["dur"] + .3: er.append(f"legenda {i + 1} com tempo invalido ({a}-{b})")
        if len(t) > 2: er.append(f"legenda {i + 1} com {len(t)} linhas")
        if i and a < leg[i - 1][1] - .05: er.append(f"legenda {i + 1} por cima da anterior")
    for a, b in m["preto"]:
        if a > .5 and b < m["dur"] - .5: er.append(f"tela preta no meio: {a}-{b} s")
    av += [f"imagem parada a partir de {x} s: conferir" for x in m["parado"]]
    return er, av


if __name__ == "__main__":
    v, s = sys.argv[1:3]; m = medir(v); m["abertura"] = abertura(v); er, av = avaliar(m, legendas(Path(s).read_text(encoding="utf8")))
    print("VNC_CONFERENCIA", json.dumps(m)); [print("VNC_CONFERENCIA_ERRO", x) for x in er]; [print("VNC_CONFERENCIA_AVISO", x) for x in av]
    if len(sys.argv) > 3: _ff("-y", "-i", v, "-vf", "fps=1,scale=180:320,tile=8x10", "-frames:v", "1", "-q:v", "3", sys.argv[3])
    print("VNC_CONFERENCIA_STATUS", "REPROVADO" if er else "APROVADO"); sys.exit(1 if er else 0)
