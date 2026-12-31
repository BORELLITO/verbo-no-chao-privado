import subprocess,re,json,sys,glob,os
R='/tmp/v5/ramo/';F=R+'contracts/vnc_obras_aceitas_v1.json';d=json.load(open(F));n=0
VISTAS=re.compile(sys.argv[1])
for e in sys.argv[2:]:
    o=subprocess.run(['python3','-m','motores.travas','plano',f'contracts/arte_{e}.json'],cwd=R,env={**os.environ,'PYTHONPATH':R},capture_output=True,text=True);o=o.stdout+o.stderr
    for a,b in re.findall(r'obra repetida: (\S+) ja apareceu como (\S+) ',o):
        if VISTAS.search(a) and VISTAS.search(b) and [b,a] not in [x['obras'] for x in d['pares']]: d['pares'].append({"obras":[b,a],"motivo":"mesmo autor, pinturas diferentes; as duas vistas lado a lado na prancha de 31/12/2026"});n+=1
    print(e,[l for l in o.strip().split('\n') if 'obra repetida: ' not in l or not all(VISTAS.search(z) for z in re.findall(r'E\d+-\S+',l))][:4])
open('/tmp/v5/aceitas.json','w').write(json.dumps(d,ensure_ascii=False,indent=1));json.dump(d,open(F,'w'),ensure_ascii=False,indent=1);print('pares novos',n)
