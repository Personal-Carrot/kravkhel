import sys
import kravkhel_rutas as R
import kravkhel_cursiva as C, kravkhel_estampa as S
P=S.P; ink=P['ink']; s=1.6
o=S.svg(1500,640); tx=[f'<text x="20" y="30" fill="{P["txt"]}" font-size="22" font-family="Georgia,serif">Clave de la cursiva: un bloque en una fila (sin sello)</text>']
o.append('<g filter="url(#rough)">')
def lab(x,y,t,sz=15,a='middle'): tx.append(f'<text x="{x}" y="{y}" fill="{P["txt"]}" font-size="{sz}" text-anchor="{a}" font-family="Georgia,serif">{t}</text>')
x=60
for t,n in [(1,'1 raya alta'),(2,'2 vertical'),(3,'3 /'),(4,'4 \\'),(5,'5 gruesa baja')]:
    o.append(f'<path d="M{x-30} 110H{x+30}" stroke="{ink}" stroke-width="2.4"/>'); C.trazo(o,t,x,110,s*1.6,ink); lab(x,160,n); x+=130
lab(52,70,'Marcas de ranura (6 por bloque, cada una a su ancho fijo sobre el hilo; hueco = 0)',17,'start')
y=360; s2=s*1.9; x0=120
b=dict(w='x',c='130452',sw=1,ne=2,m=2,se=1,band='an')
xe=C.celda(o,x0,y,b,s2,ink)
for xx,yy,t in [(x0+6*s2,y-110,'entrada (rol o multiplicador)'),(x0+(C.X0+30)*s2,y-80,'seis ranuras r1…r6'),(x0+(C.XT+8)*s2,y-110,'cola: tiempo arriba, modal abajo')]:
    lab(xx,yy,t,14)
lab(xe-10,y+95,'salida = aspecto',14); lab(x0+(C.X0+22)*s2,y+95,'banda de derivación',14)
y=540; x=60
for sw,n in [(1,'Γ agente'),(2,'L paciente'),(3,'⊢ otro'),(4,'∩ posesión')]:
    C.celda(o,x,y,dict(c='000000',sw=sw),1.2,ink); lab(x+30,y+40,n); x+=140
for se,n in [(1,'salida ↑ = -s'),(2,'salida ↓ = -r')]:
    C.celda(o,x,y,dict(c='000000',se=se),1.2,ink); lab(x+30,y+40,n); x+=140
C.celda(o,x,y,dict(c='201111',sw=3,num=True),1.2,ink); lab(x+30,y+40,'numeral: 3 puntos'); x+=170
C.celda(o,x,y,dict(c='000000',ne=3,m=4),1.2,ink); lab(x+30,y+40,'3 rayas ↑ tiempo'); lab(x+30,y+60,'4 puntos ↓ modal')
o.append('</g>'); o+=tx; o.append('</svg>'); open(str(R.LAMINAS / 'cursiva_clave.svg'),'w').write('\n'.join(o))
S.png(str(R.LAMINAS / 'cursiva_clave.svg'),str(R.LAMINAS / 'cursiva_clave.png'))
