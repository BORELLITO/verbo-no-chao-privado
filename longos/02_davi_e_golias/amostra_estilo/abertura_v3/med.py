import json,glob,numpy as np,soundfile as sf
R=[r for f in sorted(glob.glob('rel_*.json')) for r in json.load(open(f))]
def f0(x,sr):
    o=[]
    for i in range(0,len(x)-1200,480):
        y=x[i:i+1200]
        if np.sqrt((y**2).mean())<.02: continue
        y=y-y.mean();a=np.correlate(y,y,'full')[1199:];l=slice(sr//260,sr//65);k=np.argmax(a[l])+l.start
        if a[k]>.45*a[0]: o.append(sr/k)
    return np.array(o)
for r in sorted(R,key=lambda r:(r['linha'],-r.get('nota',0))):
    if 'erro' in r: print(r);continue
    x,sr=sf.read(r['arq']);p=f0(x.astype(float),sr);s=12*np.log2(p/np.median(p));W=r['palavras']
    print(r['linha'],r['tomada'],r['seg'],r['nota'],'f0',round(np.median(p)),'var',round(np.percentile(s,90)-np.percentile(s,10),1),'conf',round(min(w[3] for w in W),2),'|',r['ouvido'],'|',' '.join(f"{w[1]}" for w in W))
