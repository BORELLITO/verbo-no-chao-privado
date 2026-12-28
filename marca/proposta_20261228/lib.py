import random
G='#FFB84D'; C='#F6EEDD'; P='#0A090D'; T='#15110D'
def rasga(w,h,s=3,a=7,n=26):
    r=random.Random(s);top=[(i*w/n,r.uniform(0,a)) for i in range(n+1)];bot=[(w-i*w/n,h-r.uniform(0,a)) for i in range(n+1)]
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in top+bot)+'Z'
# simbolos em caixa 200x200, chao em y=172
def s1(pg=C,gd=G,ch=G,fd=None):
    return f'''<path d="M100 166 C96 120 70 62 22 30 L12 44 C52 78 80 124 88 166Z" fill="{pg}" opacity=".55"/><path d="M100 166 C104 120 130 62 178 30 L188 44 C148 78 120 124 112 166Z" fill="{pg}" opacity=".55"/>
<path d="M100 166 C98 116 82 58 40 18 L22 30 C64 66 92 118 100 166Z" fill="{pg}"/><path d="M100 166 C102 116 118 58 160 18 L178 30 C136 66 108 118 100 166Z" fill="{pg}"/>
<path d="M100 20 L100 20 C112 60 106 110 100 150 C94 110 88 60 100 20Z" fill="{gd}"/><rect x="14" y="170" width="172" height="12" rx="2" fill="{ch}"/>'''
def s2(pg=C,gd=G,ch=G,fd=None):
    return f'''<path d="M94 18h12v30h26v12h-26v64h-12v-64h-26v-12h26z" fill="{gd}"/>
<path d="M100 158 C76 134 46 128 12 132 L12 74 C40 70 66 74 86 88 L86 118 Q92 126 100 132Z" fill="{pg}"/><path d="M100 158 C124 134 154 128 188 132 L188 74 C160 70 134 74 114 88 L114 118 Q108 126 100 132Z" fill="{pg}"/>
<rect x="14" y="170" width="172" height="12" rx="2" fill="{ch}"/>'''
def s3(pg=C,gd=G,ch=G,fd=None):
    return f'''<path d="M92 14 L108 14 L160 128 C138 124 116 130 100 144 C84 130 62 124 40 128Z" fill="{gd}"/>
<path d="M97 164 C78 146 48 138 10 142 L26 122 C56 118 82 126 97 142Z" fill="{pg}"/><path d="M103 164 C122 146 152 138 190 142 L174 122 C144 118 118 126 103 142Z" fill="{pg}"/>
<rect x="14" y="172" width="172" height="12" rx="2" fill="{ch}"/>'''
CSS='''@font-face{font-family:PF;src:url(PlayfairDisplay-Bold.woff2)}@font-face{font-family:AB;src:url(ArchivoBlack-Regular.ttf)}@font-face{font-family:AH;src:url(AtkinsonHyperlegibleNext-Bold.ttf)}*{margin:0;box-sizing:border-box}'''
def logo(sim,cor=C,strip=G,ink=T):  # empilhado, caixa 600x620
    return f'''<svg viewBox="0 0 600 600" xmlns="http://www.w3.org/2000/svg"><g transform="translate(180,0) scale(1.2)">{sim}</g>
<text x="300" y="400" font-family="PF" font-size="172" text-anchor="middle" fill="{cor}" textLength="560" lengthAdjust="spacingAndGlyphs">VERBO</text>
<g transform="translate(20,432) rotate(-1.2 280 60)"><path d="{rasga(560,124)}" fill="{strip}"/><text x="280" y="98" font-family="AB" font-size="100" text-anchor="middle" fill="{ink}" textLength="500" lengthAdjust="spacingAndGlyphs">NO CHÃO</text></g></svg>'''
def sA(pg=C,gd=G,som='#A79F8F'):   # V de Verbo = Biblia aberta; a cruz de luz nasce no meio. caixa 200x184
    return f'''<path d="M100 184 C94 132 66 76 8 40 L-4 58 C44 90 74 134 84 184Z" fill="{som}"/><path d="M100 184 C106 132 134 76 192 40 L204 58 C156 90 126 134 116 184Z" fill="{som}"/>
<path d="M100 184 C98 126 78 66 30 20 L6 40 C56 76 90 128 100 184Z" fill="{pg}"/><path d="M100 184 C102 126 122 66 170 20 L194 40 C144 76 110 128 100 184Z" fill="{pg}"/>
<path d="M93 0h14v34h27v14h-27v74q-3 22 -7 32q-4 -10 -7 -32v-74h-27v-14h27z" fill="{gd}"/>'''
def sB(pg=C,gd=G,som='#A79F8F'):
    return f'''<path d="M93 0h14v38h30v14h-30v84h-14v-84h-30v-14h30z" fill="{gd}"/>
<path d="M96 184 C70 158 34 152 -4 158 L-4 74 C32 68 62 74 82 92 L82 140 Q90 150 96 156Z" fill="{pg}"/><path d="M104 184 C130 158 166 152 204 158 L204 74 C168 68 138 74 118 92 L118 140 Q110 150 104 156Z" fill="{pg}"/>'''
def sC(pg=C,gd=G,som='#A79F8F'):
    return f'''<path d="M90 0 L110 0 L168 132 C142 128 118 134 100 150 C82 134 58 128 32 132Z" fill="{gd}"/>
<path d="M95 184 C74 160 36 150 -6 156 L14 128 C50 122 80 132 95 152Z" fill="{pg}"/><path d="M105 184 C126 160 164 150 206 156 L186 128 C150 122 120 132 105 152Z" fill="{pg}"/>'''
CLARO=dict(pg='#241910',gd='#D67F16',som='#8d7c66')
def nome(cor=C,strip=G,ink=T,y=0):   # caixa 600x290
    return f'''<g transform="translate(0,{y})"><text x="300" y="150" font-family="PF" font-size="200" text-anchor="middle" fill="{cor}" textLength="590" lengthAdjust="spacingAndGlyphs">VERBO</text>
<g transform="translate(6,166) rotate(-1.2 294 60)"><path d="{rasga(588,122)}" fill="{strip}"/><text x="294" y="98" font-family="AB" font-size="102" text-anchor="middle" fill="{ink}" textLength="520" lengthAdjust="spacingAndGlyphs">NO CHÃO</text></g></g>'''
def pilha(s,**k): return f'<svg viewBox="0 0 600 600" xmlns="http://www.w3.org/2000/svg"><g transform="translate(160,8) scale(1.4)">{s}</g>{nome(y=292,**k)}</svg>'
def deitado(s,**k): return f'<svg viewBox="0 0 960 300" xmlns="http://www.w3.org/2000/svg"><g transform="translate(12,24) scale(1.42)">{s}</g><g transform="translate(350,0)">{nome(**k)}</g></svg>'
def avatar(s):   # 400x400
    return f'''<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="g" cx=".5" cy=".42" r=".6"><stop offset="0" stop-color="#6b4518"/><stop offset=".55" stop-color="#1d1410"/><stop offset="1" stop-color="#08070b"/></radialGradient></defs><rect width="400" height="400" fill="url(#g)"/><g transform="translate(76,64) scale(1.24)">{s}</g><g transform="translate(-10,290)"><path d="{rasga(420,140,s=5,a=9,n=18)}" fill="{G}"/></g></svg>'''
