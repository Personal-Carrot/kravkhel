import sys
import kravkhel_rutas as R
import kravkhel_estampa as S
from kravkhel_estilo2 import forma
P=S.P; ink=P['ink']
res=[l.split() for l in open(str(R.GLIFOS / 'banda_reservas.txt')) if l.strip() and not l.startswith('#')]
o=S.svg(1300,560); tx=[]
def lab(x,y,t,sz=16,a='middle',c=None): tx.append(f'<text x="{x}" y="{y}" fill="{c or P["txt"]}" font-size="{sz}" text-anchor="{a}" font-family="Georgia,serif">{t}</text>')
lab(30,40,'Banda ampliada: seis formas y siete códigos reservados',24,'start')
o.append('<g filter="url(#rough)">')
x=100
for t,n in [(0,'0 vacía'),(1,'1 punto'),(2,'2 cruz'),(3,'3 triángulo'),(4,'4 cuadrado'),(5,'5 arco'),(6,'6 rombo')]:
    o.append(f'<rect x="{x-30}" y="90" width="60" height="60" fill="{P["panel"]}" stroke="{ink}" stroke-width="1.8"/>')
    if t: forma(o,t,x,120,20,P)
    lab(x,176,n,15); x+=150
lab(30,235,'Marcas con arco (5) o rombo (6): b3 = (b1 + b2) mod 7. Las 24 marcas con formas 0 a 4 conservan b3 = (b1 + b2) mod 5.',16,'start')
x=110
for i,(n,c,b) in enumerate(res):
    cx=x+(i%4)*290; cy=330+(i//4)*150
    for j,d in enumerate(c):
        bx=cx+j*64
        o.append(f'<rect x="{bx-28}" y="{cy-28}" width="56" height="56" fill="{P["panel"]}" stroke="{ink}" stroke-width="1.8"/>')
        if int(d): forma(o,int(d),bx,cy,18,P)
    lab(cx+64,cy+58,f'{n} · {c} · β {b}',15)
o.append('</g>'); o+=tx; o.append('</svg>'); open(str(R.LAMINAS / 'banda_ampliada.svg'),'w').write('\n'.join(o))
S.png(str(R.LAMINAS / 'banda_ampliada.svg'),str(R.LAMINAS / 'banda_ampliada.png'))
