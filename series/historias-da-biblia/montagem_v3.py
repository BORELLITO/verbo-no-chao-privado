"""Montador offline de prévias em camadas para Histórias da Bíblia."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont, ImageOps

MODE = 'historias-da-biblia/montagem-v3'
FPS = 60
SAFE = (0.09, 0.12, 0.86, 0.80)
RESOLUTIONS = {(720, 1280), (1080, 1920)}
MODES = {'macro', 'cenario', 'ficha', 'contraplano', 'retorno'}
PLAN_BEATS = ('gancho', 'escalada', 'virada', 'desfecho', 'cta')
PASSES = ('sem_som', 'oclusao_recorte', 'tipografia_legendas', 'sincronia')
BICUBIC = Image.Resampling.BICUBIC
LANCZOS = Image.Resampling.LANCZOS


def digest(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()


def obj(v):
    return v if isinstance(v, dict) else {}


def seq(v):
    return v if isinstance(v, list) else []


def string(v):
    return isinstance(v, str) and bool(v.strip())


def integer(v):
    return type(v) is int


def nums(v, n):
    return isinstance(v, list) and len(v) == n and all(type(x) in (float, int)
        and -4 <= x <= 4 for x in v)


def file_error(spec, root):
    s = obj(spec)
    name, sha = s.get('path'), s.get('sha256')
    if not string(name) or Path(name).is_absolute() or not string(sha) or not re.fullmatch('[0-9a-f]{64}', sha):
        return 'arquivo relativo e SHA-256 obrigatórios'
    p = (root / name).resolve()
    try:
        if not p.is_relative_to(root.resolve()) or not p.is_file() or digest(p) != sha:
            return 'arquivo ausente, fora do pacote ou hash divergente'
    except OSError:
        return 'não foi possível ler o arquivo'
    return None


def validate(plan, root):
    e = []
    require = lambda ok, msg: None if ok else e.append(msg)
    p = obj(plan)
    require(p.get('motor') == MODE and p.get('projeto') == 'verbo-no-chao', 'projeto/perfil incorreto')
    require(p.get('estado') == 'PREVIA_INTERNA' and p.get('publicacao_autorizada') is False,
            'motor V3 só exporta prévia interna')
    require(any(p.get('resolucao') == list(x)
            for x in RESOLUTIONS) and all(integer(x) for x in seq(p.get('resolucao'))), 'resolução 9:16 inválida')
    require(p.get('fps') == FPS and integer(p.get('fps')), '60 fps obrigatórios')
    total = p.get('quadros')
    require(integer(total) and 1 <= total <= 65*FPS, 'duração inválida (limite 65 s)')
    for k in ('titulo', 'passagem', 'pergunta', 'entrega'):
        require(string(p.get(k)), f'{k} ausente')
    if p.get('escopo') == 'episodio':
        require(integer(total) and 61*FPS <= total <= 65*FPS, 'episódio curto: 61 a 65 s')
        a = seq(p.get('arco'))
        require([obj(b).get('etapa') for b in a] == list(PLAN_BEATS) and
                all(string(obj(b).get('funcao')) for b in a), 'arco incompleto ou fora de ordem')
    else:
        require(p.get('escopo') == 'teste', 'escopo inválido')
    assets = obj(p.get('assets'))
    hashes = []
    for k, raw in assets.items():
        a = obj(raw)
        require(a.get('projeto') == 'verbo-no-chao' and a.get('tipo') in ('imagem', 'audio'),
                f'{k}: projeto ou tipo de asset incorreto')
        require(string(a.get('origem')) and a.get('direitos') in ('VERIFICADOS', 'PENDENTES'),
                f'{k}: origem/direitos inexistentes')
        err = file_error(a, root)
        if err:
            e.append(f'{k}: {err}')
        else:
            hashes.append(a['sha256'])
    require(len(hashes) == len(set(hashes)), 'mesmos bytes sob IDs diferentes')
    require(obj(assets.get(p.get('audio') if isinstance(p.get('audio'), str) else '')).get('tipo')
            == 'audio', 'faixa de áudio materializada obrigatória')
    end, modes, deep, annotated, ids = 0, set(), False, False, set()
    for i, raw in enumerate(seq(p.get('planos'))):
        shot = obj(raw)
        tag = f'plano {i+1}'
        mode = shot.get('modo')
        if isinstance(mode, str) and mode in MODES:
            modes.add(mode)
        else:
            e.append(f'{tag}: modo inválido')
        require(string(shot.get('funcao')), f'{tag}: função editorial ausente')
        f0, f1 = shot.get('inicio'), shot.get('fim')
        if integer(f0) and integer(f1) and f0 == end and f1 > f0:
            end = f1
        else:
            e.append(f'{tag}: lacuna, sobreposição ou intervalo inválido')
        roles, motions, lids = [], [], set()
        for l in map(obj, seq(shot.get('camadas'))):
            lid, aid, role = l.get('id'), l.get('asset'), l.get('papel')
            if string(lid) and lid not in lids:
                lids.add(lid)
            else:
                e.append(f'{tag}: ID de camada ausente ou repetido')
            require(isinstance(aid, str) and obj(assets.get(aid)).get('tipo') == 'imagem',
                    f'{tag}: camada sem imagem do pacote')
            rect, mov = l.get('rect'), l.get('mov')
            require(nums(rect, 4) and 0 < rect[2] <= 3 and 0 < rect[3] <= 3,
                    f'{tag}: retângulo inválido')
            require(nums(mov, 2) and all(abs(x) <= .45 for x in mov), f'{tag}: movimento inválido')
            require(role in ('fundo','sujeito','frente','peça'), f'{tag}: papel inválido')
            roles.append(role)
            if nums(mov, 2):
                motions.append(tuple(mov))
        if mode == 'cenario':
            require(roles == ['fundo','sujeito','frente'] and len(set(motions)) == 3,
                    f'{tag}: cenário exige fundo, sujeito e frente com movimentos distintos')
            deep |= len(roles) == len(motions) == len(set(motions)) == 3
        elif not roles:
            e.append(f'{tag}: nenhuma camada')
        require(isinstance(shot.get('marcas', []), list), f'{tag}: marcas devem ser lista')
        for note in map(obj, seq(shot.get('marcas'))):
            uv = note.get('uv')
            valid = (string(note.get('camada')) and note['camada'] in lids and nums(uv,2)
                     and all(0 <= v <= 1 for v in uv) and string(note.get('texto'))
                     and len(note['texto']) <= 23)
            require(valid, f'{tag}: marca sem âncora ou texto inválido')
            annotated |= valid and mode == 'ficha'
        wipe = shot.get('wipe')
        if wipe is not None:
            a = obj(assets.get(wipe)) if isinstance(wipe, str) else {}
            require(i > 0 and a.get('tipo') == 'imagem' and integer(f0) and integer(f1)
                    and f1-f0 >= 30, f'{tag}: transição de objeto inválida')
        name = shot.get('id')
        require(string(name) and name not in ids, f'{tag}: ID inválido/repetido')
        if string(name):
            ids.add(name)
        require(isinstance(shot.get('legendas', []), list), f'{tag}: legendas devem ser lista')
        for cap in map(obj, seq(shot.get('legendas'))):
            text = cap.get('texto')
            a, b = cap.get('inicio'), cap.get('fim')
            require(string(text) and len(text.splitlines()) <= 2 and
                    all(len(row) <= 38 for row in text.splitlines()) and
                    all(integer(v) for v in (a,b,f0,f1)) and f0 <= a < b <= f1,
                    f'{tag}: legenda fora do plano/faltando/longa')
    require(end == total, 'timeline não cobre duração')
    require({'macro','cenario','ficha'} <= modes and deep and annotated,
            'faltam macro, profundidade construída ou ficha com anotação')
    return e


def cubic(u):
    u = min(1, max(0, u))
    return u*u*(3-2*u)


def layout(l, u, w, h):
    x,y,rw,rh = l['rect']
    dx,dy = l['mov']
    k = cubic(u)
    return round((x+dx*k)*w), round((y+dy*k)*h), max(1,round(rw*w)), max(1,round(rh*h))


def font(size):
    return ImageFont.truetype('DejaVuSans-Bold.ttf', size)


def track(receipt, path, qa):
    """Review is linked to the exact file. Evidence is not automatically authenticated."""
    if (not isinstance(receipt, dict) or receipt.get('estado') != 'PREVIA_INTERNA'
            or receipt.get('video_sha256') != digest(path)):
        return ['hash da prévia/revisão incompatível']
    return [k for k in PASSES if not string(obj(qa).get(k))]


def render(plan, root, output):
    errors = validate(plan, root)
    if errors:
        raise ValueError('; '.join(errors))
    w,h = plan['resolucao']
    n = plan['quadros']
    if output.resolve().suffix.lower() != '.mp4':
        raise ValueError('saída deve ser MP4')
    receipt_path = output.with_suffix('.recibo.json')
    if output.exists() or receipt_path.exists():
        raise ValueError('preserve a versão existente; escolha uma saída nova')
    shots = plan['planos']
    opened = {}
    plates = {}
    def image(k):
        if k not in opened:
            with Image.open(root / plan['assets'][k]['path']) as im:
                opened[k] = im.convert('RGBA')
        return opened[k]
    def render_frame(s, elapsed):
        out = Image.new('RGBA',(w,h),(8,15,17,255))
        u = elapsed/max(1,s['fim']-s['inicio']-1)
        notes=s.get('marcas',[])
        for l in s['camadas']:
            x,y,rw,rh=layout(l,u,w,h)
            key = (l['asset'], rw, rh, l['papel'])
            if key not in plates:
                source = image(l['asset'])
                plates[key] = (ImageOps.fit(source,(rw,rh),LANCZOS) if l['papel']=='fundo'
                              else ImageOps.contain(source,(rw,rh),LANCZOS))
            plate = plates[key]
            px0, py0 = x+(rw-plate.width)//2, y+(rh-plate.height)//2
            out.alpha_composite(plate,(px0,py0))
            d=ImageDraw.Draw(out)
            for note in notes:
                if note['camada'] != l['id']:
                    continue
                px,py=note['uv']
                cx,cy=round(px0+px*plate.width),round(py0+py*plate.height)
                tx=min(round(w*SAFE[2])-90,max(round(w*SAFE[0])+90,cx))
                ty=max(round(h*.22),cy-round(h*.095))
                if elapsed >= 12:
                    r=round(w*.025)
                    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline='#edb378',width=3)
                    d.line((cx,cy-r,tx,ty+16),fill='#edb378',width=2)
                    d.text((tx,ty),note['texto'],font=font(w//34),anchor='mm',
                           fill='#f8e9ce',stroke_width=3,stroke_fill='#101718')
        d=ImageDraw.Draw(out)
        for y,label,sz in [(0.137,'VERBO NO CHÃO  /  '+plan['passagem'],30),
                           (0.218,s.get('rotulo',''),15)]:
            if string(label):
                d.text((round(w*SAFE[0]),round(h*y)),label[:53],font=font(w//sz),
                       fill='#f6e6c7',stroke_width=2,stroke_fill='#101718')
        for cap in s.get('legendas',[]):
            if cap['inicio']<=s['inicio']+elapsed<cap['fim']:
                style = font(w//21)
                for size in range(w//21, w//25-1, -1):
                    style=font(size)
                    if max(d.textlength(row,font=style) for row in cap['texto'].splitlines())+6 <= (
                        SAFE[2]-SAFE[0])*w:
                        break
                else:
                    raise ValueError('legenda não cabe em área segura mantendo legibilidade')
                d.multiline_text((round(w*.475),round(h*.748)),cap['texto'],
                    font=style,anchor='mm',align='center',spacing=5,
                    fill='#fffaee',stroke_width=3,stroke_fill='#121416')
        return out
    aud=root / plan['assets'][plan['audio']]['path']
    with tempfile.TemporaryDirectory(prefix='vnc-v3-',dir=output.parent) as tmp:
        video=Path(tmp)/'preview.mp4'
        command=['ffmpeg','-v','error','-nostdin','-f','rawvideo','-pix_fmt','rgb24',
            '-s',f'{w}x{h}','-r',str(FPS),'-i','pipe:0','-i',str(aud),'-map','0:v:0',
            '-map','1:a:0','-af','apad','-t',str(n/FPS),'-c:v','libx264','-preset','veryfast',
            '-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags',
            '+faststart',str(video)]
        current=0
        child=subprocess.Popen(command,stdin=subprocess.PIPE)
        try:
            for frame in range(n):
                if frame>=shots[current]['fim']:
                    current+=1
                shot=shots[current]; elapsed=frame-shot['inicio']
                out=render_frame(shot,elapsed)
                if shot.get('wipe') and elapsed<24:
                    prev=shots[current-1]
                    old=render_frame(prev,prev['fim']-prev['inicio']-1)
                    x=round(w*cubic(elapsed/23))
                    if x<w:
                        old.paste(out.crop((0,0,x,h)),(0,0))
                        strip_w=round(w*.11)*min(1, max(0,(23-elapsed)/5))
                        strip_w=max(1,round(strip_w))
                        strip=image(shot['wipe']).resize((strip_w,h),BICUBIC)
                        old.alpha_composite(strip,(x-strip_w//2,0))
                        out=old
                child.stdin.write(out.convert('RGB').tobytes())
            child.stdin.close()
            if child.wait():
                raise ValueError('FFmpeg falhou; nenhuma prévia promovida')
        finally:
            if child.poll() is None:
                child.kill()
                child.wait()
            if child.stdin and not child.stdin.closed:
                try:
                    child.stdin.close()
                except BrokenPipeError:
                    pass
        subprocess.run(['ffmpeg','-v','error','-xerror','-nostdin','-i',str(video),
                        '-f','null','-'],check=True)
        probe=subprocess.check_output(['ffprobe','-v','error','-show_entries',
            'stream=codec_type,width,height,avg_frame_rate,nb_frames,duration','-of','json',str(video)])
        streams=json.loads(probe)['streams']
        v=next((s for s in streams if s['codec_type']=='video'),{})
        a=next((s for s in streams if s['codec_type']=='audio'),{})
        if (v.get('width'),v.get('height'),v.get('avg_frame_rate'),int(v.get('nb_frames',0))) != (
                w,h,'60/1',n) or abs(float(a.get('duration','-1'))-n/FPS) > .06:
            raise ValueError('FFprobe: duração, quadros, formato ou áudio incorretos')
        receipt={'motor':MODE,'estado':'PREVIA_INTERNA','video_sha256':digest(video),
                 'quadros':n,'fps':FPS,'resolucao':[w,h],'decodificacao':True,
                 'qa_humano':'PENDENTE','publicacao_autorizada':False}
        # Exclusive output creation prevents a race with another render.
        import shutil
        with output.open('xb') as dst, video.open('rb') as src:
            shutil.copyfileobj(src,dst)
        with receipt_path.open('x',encoding='utf-8') as receipt_file:
            json.dump(receipt,receipt_file,ensure_ascii=False,indent=2)
        return receipt


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('plano',type=Path)
    p.add_argument('--saida',type=Path,help='sem saída: só preflight')
    args=p.parse_args()
    try:
        proj=json.loads(args.plano.read_text(encoding='utf-8'))
        if args.saida:
            print(json.dumps(render(proj,args.plano.parent,args.saida),ensure_ascii=False))
        else:
            errors=validate(proj,args.plano.parent)
            if errors:
                raise ValueError('; '.join(errors))
            print('PASSOU: plano e arquivos; QA criativo não executado')
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        p.exit(1,f'BLOQUEADO: {exc}\n')


if __name__ == '__main__':
    main()
