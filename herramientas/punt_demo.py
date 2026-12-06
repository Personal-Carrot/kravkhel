import sys
import kravkhel_rutas as R
import kravkhel_puntua as U, kravkhel_estampa as S
from kravkhel_textos import T
def rotulo(b):
    w=b['w']
    if b.get('band') and not w.startswith('-'): w+='+'+b['band']
    if b.get('ne'): w+={1:'·rha',2:'·tha',3:'·nna'}[b['ne']]
    if b.get('m'): w+='·'+{1:'eth',2:'oth',3:'ith',4:'ash'}[b['m']]
    if b.get('se'): w+='·'+('s' if b['se']==1 else 'r')
    if b.get('sw')==4 and not b.get('num'): w+='+ath'
    return w
# lámina de marcas
Q=90; names=[('pausa','pausa, coordinación  ( , ; )'),('fin','fin de frase  ( . )'),('preg','pregunta  ( ? )'),('cita','enunciado, cita  ( : )'),('doc','fin de documento')]
W=40+len(names)*230; H=640
o=S.svg(W,H); tx=[f'<text x="20" y="30" fill="{U.P["txt"]}" font-size="20" font-family="Georgia,serif">Puntuación dibujada · cinco marcas (v3.69, prototipo)</text>']
o.append('<g filter="url(#rough)">')
for i,(k,n) in enumerate(names):
    xc=40+115+i*230
    U.marca(o,xc,80,k,Q)
    o.append(f'<g transform="rotate(180 {xc} {80+2*Q+80+Q+10})">'); U.marca(o,xc,80+2*Q+90+10,k,Q); o.append('</g>')
    tx.append(f'<text x="{xc}" y="{80+2*Q+70}" text-anchor="middle" fill="{U.P["red"]}" font-size="14" font-family="Georgia,serif">{n}</text>')
tx.append(f'<text x="20" y="{80+4*Q+130}" fill="{U.P["txt"]}" font-size="14" font-family="Georgia,serif">Fila inferior: las mismas marcas giradas 180°. Son idénticas, así que un documento boca abajo no cambia de significado.</text>')
o.append('</g>'); o+=tx; o.append('</svg>')
open(str(R.LAMINAS / 'puntuacion_marcas.svg'),'w').write('\n'.join(o)); S.png(str(R.LAMINAS / 'puntuacion_marcas.svg'),str(R.LAMINAS / 'puntuacion_marcas.png'))
# texto 2 y 3 con puntuación
for n,key in ((2,[k for k in T if k.startswith('2')][0]),(4,[k for k in T if k.startswith('4')][0])):
    ls=T[key]; par=[]
    for i,l in enumerate(ls):
        b,lag=U.escribe_p(l,doc=(i==len(ls)-1))
        for x in b:
            if not x.get('punt'): x['w']=rotulo(x)
        par.append(dict(t=l,bloques=b))
    U.render(par,str(R.LAMINAS / f'texto{n}_punt.svg'),Q=90,POR=8,titulo=key+' · con puntuación')
    S.png(str(R.LAMINAS / f'texto{n}_punt.svg'),str(R.LAMINAS / f'texto{n}_punt.png'))
print('ok')
