from b import *
def av(folhas=1):
    # V sobre o fundo escuro, com a luz vindo de cima; ocupa 66% do circulo
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" style="display:block"><defs><radialGradient id="g" cx=".5" cy=".02" r=".95"><stop offset="0" stop-color="#8E2A3C"/><stop offset=".42" stop-color="#5A1424"/><stop offset="1" stop-color="#2A0810"/></radialGradient></defs><rect width="400" height="400" fill="url(#g)"/><g transform="translate(62 82)">{V2(276,folhas=folhas,larg=24)}</g></svg>'
if __name__=='__main__':
    g('av.png',f'<style>*{{margin:0}}</style><div style="width:1080px">{av()}</div>',1080,1080)
    for n,kw in dict(principal={},claro=dict(cor='#1A110C',luz='#C27A14'),uma_cor=dict(cor='#15100C',luz='#15100C')).items():
        m,(w,h)=marca(**kw); open(n+'.svg','w').write(svg(m,w,h,1600)); g(n+'.png','<style>*{margin:0}</style>'+svg(m,w,h,1600),1600,1600*(h+8)/(w+8)+1,1)
