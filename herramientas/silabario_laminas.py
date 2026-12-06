import sys
import kravkhel_rutas as R
import kravkhel_puntua as U, kravkhel_estampa as S
import kravkhel_silabario as Z
def par(t,palabras):
    b=[]
    for p in palabras:
        bs=Z.bloques(p) if isinstance(p,str) else p
        for x in bs: x['_pal']=t+str(id(bs))
        if bs: bs[-1]['_fin']=True
        b+=bs
    return dict(t=t,bloques=b)
def plana(codes):
    out=[]
    for c,l in codes:
        out.append(dict(w=l,c=c,_pal=l+c))
    return out
# lámina 1: tabla de consonantes con vocal a (más fila de vocales y modificadores)
P1=[]
for i,fila in enumerate(Z.CONS,1):
    P1.append(par(f'clase {i}: '+' '.join(fila),[plana([(Z.codigo(c,'a',0),c+'a')]) for c in fila]))
P1.append(par('vocales (sin consonante)',[plana([(Z.codigo(None,v,0),v)]) for v in Z.VOC]))
P1.append(par('modificadores de vocal: larga, nasal, anterior redondeada',[plana([(Z.codigo('k','a',1),'ka:'),(Z.codigo('k','a',2),'ka~'),(Z.codigo('k','i',3),'kü')])]))
P1.append(par('consonante sola: cierra la sílaba anterior (1) y abre grupo (2)',[plana([(Z.codigo('n',None,1),'n(1)'),(Z.codigo('s',None,1),'s(1)'),(Z.codigo('t',None,2),'t(2)'),(Z.codigo('k',None,2),'k(2)')])]))
U.render(P1,str(R.LAMINAS / 'silabario_tabla.svg'),Q=90,POR=8,titulo='Silabario fonético · tabla (v3.78)')
S.png(str(R.LAMINAS / 'silabario_tabla.svg'),str(R.LAMINAS / 'silabario_tabla.png'))
# lámina 2: ejemplos
EJ=[('Caelan','ka.e.lan'),('Taur','ta.ur'),('Yukari','yu.ka.ri'),('Amun','a.mun'),('Zareph','za.ref'),('Thamunar','tha.mu.nar'),('Lancelot','lan.se.lot'),('Tristan','tris.tan')]
P2=[par(n+' = '+s,[s]) for n,s in EJ]
U.render(P2,str(R.LAMINAS / 'silabario_ejemplos.svg'),Q=90,POR=8,titulo='Silabario fonético · nombres de ejemplo (v3.78)')
S.png(str(R.LAMINAS / 'silabario_ejemplos.svg'),str(R.LAMINAS / 'silabario_ejemplos.png'))
