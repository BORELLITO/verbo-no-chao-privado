"""Adaptação HDB do protocolo semântico do VNC. Não chama IA, voz ou publicação."""
import hashlib,json,argparse
from pathlib import Path
from urllib.parse import urlparse

PILARES = frozenset((
    'biblical_primary_context','claims_and_interpretation','christian_integrity',
    'emotional_safety','originality_and_copyright','narrative_and_retention',
    'language_and_tts','research_evidence'))
FLAGS = ('revisao_independente','voz_liberada','publicacao_liberada','midia_liberada')
def texto(v): return isinstance(v,str) and bool(v.strip())
def host(v):
    if not texto(v): return None
    try:
        u=urlparse(v)
        return u.hostname.removeprefix('www.') if u.scheme=='https' and u.hostname else None
    except ValueError:
        return None

def verificar(m, raw, p):
    if not isinstance(m,dict) or not isinstance(p,dict):
        return ['manifesto ou parecer inválido']
    errors=[]
    def req(ok,msg):
        if not ok: errors.append(msg)
    try:
        blocos=raw.decode('utf-8').strip().split('\n\n')
    except (AttributeError,UnicodeError):
        return ['roteiro ilegível']
    req(len(blocos)==6 and all(texto(b) for b in blocos),'roteiro sem seis blocos válidos')
    digest=hashlib.sha256(raw).hexdigest()
    req(m.get('episodio')==p.get('episodio') and m.get('versao')==p.get('versao') and m.get('passagem')==p.get('passagem'), 'episódio, versão ou passagem divergente')
    req(m.get('roteiro_sha256')==p.get('roteiro_sha256')==digest,'hash do roteiro mudou')
    req({f'bloco_{i}':hashlib.sha256(b.encode()).hexdigest() for i,b in enumerate(blocos,1)}==m.get('cenas_sha256'),'hashes por bloco divergentes')
    req(p.get('tipo')=='SEMANTICA_INTERNA_IA' and all(p.get(k) is False for k in FLAGS),'parecer não pode declarar revisão independente ou liberar mídia, voz ou publicação')
    req(p.get('veredito')=='CONFERIDO_COM_RESSALVAS' and p.get('falhas_criticas')==[],'parecer pendente ou com falhas críticas')
    ls=p.get('fontes')
    ls=ls if isinstance(ls,list) else []
    src={x for x in ls if host(x)}
    req(len({host(x) for x in src})>=2,'faltam dois domínios de fontes')
    rows=p.get('pilares')
    rows=rows if isinstance(rows,list) else []
    ids=[]
    for x in rows:
        if not isinstance(x,dict): errors.append('pilar inválido'); continue
        i=x.get('bloco'); a=x.get('trecho'); name=x.get('id')
        ids.append(name if isinstance(name,str) else '')
        req(type(i) is int and 1<=i<=len(blocos) and texto(a) and a in blocos[i-1],f'trecho não existe no bloco: {name}')
        req(texto(x.get('analise')) and texto(x.get('fonte')) and x['fonte'] in src and x.get('status')=='CONFERIDO_COM_RESSALVAS', f'evidência incompleta: {name}')
    req(len(ids)==len(PILARES) and set(ids)==PILARES, 'faltam pilares ou há duplicatas')
    return errors

def main():
    a=argparse.ArgumentParser(description=__doc__)
    for n in ('manifesto','roteiro','parecer'):a.add_argument(n,type=Path)
    args=a.parse_args()
    try:
        errors=verificar(json.loads(args.manifesto.read_text()),args.roteiro.read_bytes(),json.loads(args.parecer.read_text()))
    except (OSError,ValueError) as e:
        errors=[str(e)]
    print('BLOQUEADO: '+'; '.join(errors) if errors else 'PASSOU: parecer de texto ancorado à versão; não libera voz ou publicação.')
    return bool(errors)

if __name__=='__main__': raise SystemExit(main())
