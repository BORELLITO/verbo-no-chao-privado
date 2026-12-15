"""Travas estruturais offline. Nunca publica, gera voz ou autentica evidências."""
import argparse
import json
import math
import re
from pathlib import Path

STAGES = ('roteiro', 'pre-voz', 'revisao', 'publicacao')
DESTINATIONS = {'kwai', 'youtube', 'instagram', 'tiktok', 'facebook'}

def validate(d, stage):
    errors = []
    def req(test, label):
        if not test:
            errors.append(label)
    def nonempty(v):
        return isinstance(v, str) and bool(v.strip())
    def sha(v):
        return nonempty(v) and re.fullmatch(r'[0-9a-fA-F]{64}', v) is not None
    def obj(k):
        v = d.get(k)
        return v if isinstance(v, dict) else {}
    def num(v):
        return type(v) in (int, float) and math.isfinite(v)
    if stage not in STAGES or not isinstance(d, dict):
        return ['etapa ou manifesto inválido']
    req(type(d.get('episodio')) is int and d['episodio'] >= 1, 'numeração')
    for k in ('titulo', 'passagem'):
        req(nonempty(d.get(k)), k)
    script = d.get('roteiro_sha256')
    req(sha(script), 'hash do roteiro')
    if stage == 'pre-voz':
        editor, voice = obj('pre_voz'), obj('geracao')
        req(nonempty(editor.get('evidencia')) and editor.get('roteiro_sha256') == script, 'pré-voz vinculada ao roteiro')
        req(nonempty(voice.get('autorizacao')) and voice.get('roteiro_sha256') == script, 'autorização da geração vinculada ao roteiro')
        req(voice.get('direitos_confirmados') is True, 'direitos da conta e da voz')
    if stage in ('revisao', 'publicacao'):
        video = obj('video')
        vhash = video.get('sha256')
        if stage == 'publicacao':
            req(video.get('estado') != 'PREVIA_INTERNA', 'prévia interna não é master')
            req(video.get('perfil') != 'historias-da-biblia/montagem-v3'
                or (video.get('estado') == 'MASTER_REVISADO'
                    and nonempty(video.get('qa_completo'))),
                'V3 exige master separado e evidência de QA integral')
        req(sha(vhash), 'hash do vídeo')
        req(video.get('largura') == 720 and video.get('altura') == 1280 or video.get('largura') == 1080 and video.get('altura') == 1920, 'formato vertical 9:16')
        dur, cta, speech, subtitle = (video.get(k) for k in ('duracao_s','cta_inicio_s','ultima_fala_s','ultima_legenda_s'))
        req(num(dur) and 61 <= dur <= 65, '61–65 segundos com CTA')
        req(all(num(v) for v in (speech,subtitle,cta,dur)) and 0 < min(speech,subtitle) <= max(speech,subtitle) < cta < dur, 'CTA depois de fala e legenda')
        req(nonempty(video.get('qa')), 'evidência de QA')
        for k in ('capa_sha256','legenda_post_sha256'):
            req(sha(d.get(k)), k)
        if stage == 'publicacao':
            approve, pub, rights = obj('aprovacao'), obj('publicacao'), obj('licencas')
            req(all(nonempty(rights.get(k)) for k in ('voz','trilha','imagens','efeitos')), 'evidências de direitos')
            req(nonempty(approve.get('evidencia')) and approve.get('video_sha256') == vhash, 'aprovação do vídeo exato')
            req(isinstance(pub.get('destino'),str) and pub['destino'].strip().lower() in DESTINATIONS, 'destino específico')
            req(nonempty(pub.get('autorizacao')) and pub.get('video_sha256') == vhash and all(pub.get(k)==d.get(k) for k in ('capa_sha256','legenda_post_sha256')), 'autorização do pacote exato')
            req(nonempty(pub.get('verificacao_sem_duplicata')), 'busca por duplicata no destino')
    return errors

def main():
    p = argparse.ArgumentParser()
    p.add_argument('manifesto', type=Path)
    p.add_argument('etapa', choices=STAGES)
    args = p.parse_args()
    try:
        errors = validate(json.loads(args.manifesto.read_text(encoding='utf-8')), args.etapa)
    except (OSError, ValueError) as exc:
        errors = [f'manifesto ilegível: {exc}']
    print('BLOQUEADO: ' + '; '.join(errors) if errors else 'PASSOU (campos e coerência; não publica)')
    return bool(errors)

if __name__ == '__main__':
    raise SystemExit(main())
