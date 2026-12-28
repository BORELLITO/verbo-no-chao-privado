from ban import *
import subprocess
def g(n,h,w,H,tr=0):
    open('x.html','w').write(h);subprocess.run(['python3','shot.py','x.html',n,str(int(w)),str(int(H))]+(['t'] if tr else []),check=True)
if __name__=='__main__':
    g('yt.png',banner(2560,1440,1.1,590,1735,fy=-8),2560,1440)
    g('fb.png',banner(1640,924,.8,150,1130,lw=580),1640,924)
    from PIL import Image
    b=Image.open('yt.png').convert('RGB');S=Image.new('RGB',(1600,900+265+440+510),(60,60,60))
    S.paste(b.resize((1600,900)),(0,0));S.paste(b.crop((0,508,2560,932)).resize((1600,265)),(0,905));S.paste(b.crop((507,508,2053,932)),(0,1175))
    f=Image.open('fb.png').convert('RGB');S.paste(f.resize((890,501)),(0,1608));S.paste(f.crop((0,158,1640,766)).resize((700,259)),(900,1608));S.save('v.jpg')
