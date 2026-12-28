from k import *
GR="url(grao.png)"
def banner(W,H,k,tx,face,lw=720,fy=-20):
    """tx = x do texto; face = x do rosto (px finais); k = escala do quadro pintado"""
    iw=1080*k; left=face-620*k; top=H/2+fy-560*k
    m,(w,h)=marca(); t,tw=txt('A Bíblia para a vida real',CAR,34,.005)
    bh=lw*h/w; gap=bh*.27; th=lw*.075
    return f'''<style>*{{margin:0}}</style><div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;background:{B}">
<div style="position:absolute;left:{left}px;top:{top}px;width:{iw}px;height:{1920*k}px;background:url(saulo.png) 0 0/100% 100%;filter:contrast(1.06) saturate(1.04);-webkit-mask-image:linear-gradient(90deg,transparent 0,#0003 14%,#000c 32%,#000 46%,#000 76%,transparent 99%),linear-gradient(transparent 1%,#0008 12%,#000 20%,#000 50%,transparent 62%);-webkit-mask-composite:source-in"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,{B} {tx/W*100-6:.1f}%,#0b0807d8 {(tx+lw*.6)/W*100:.1f}%,#0b080700 {(tx+lw*1.22)/W*100:.1f}%)"></div>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse {W*.30}px {H*.62}px at {tx+lw*.55}px {H*.06}px,#c98a3a38 0,#c98a3a12 48%,transparent 100%)"></div>
<div style="position:absolute;inset:0;background:{GR};opacity:.13;mix-blend-mode:overlay"></div>
<div style="position:absolute;left:{tx}px;top:{H/2-(bh+gap+th*.75)/2}px">{svg(m,w,h,lw)}<svg width="{lw}" viewBox="0 0 {tw:.0f} 44" style="display:block;margin-top:{gap}px;overflow:visible">{t}</svg></div></div>'''
