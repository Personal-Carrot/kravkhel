#!/usr/bin/env python3
"""Página de muestra del Kravkhel (v3.88): título con sello de casa, cabecera, sangrado, número de página, fin de documento.
Edición limpia (solo glifos)."""
import kravkhel_rutas as R
import sys
import kravkhel_puntua as U, kravkhel_estampa as S
from kravkhel_puntua import escribe_p, marca
P=S.P; Q=56; BW=2*Q+26; POR=8; k=Q/96
MX=60
def huso(o,x1,x2,y,w=12): S.E.huso(o,x1,y,x2,y,w,P)
def sello_casa(o,x0,y0,Q=Q):
    """Sello de casa Varkhan: lobo tuerto (un ojo abierto, el otro cruzado por una cicatriz) en marco de bloque."""
    u=Q/100; cx,cy=x0+Q,y0+Q
    o.append(f'<rect x="{x0-6}" y="{y0-6}" width="{2*Q+12}" height="{2*Q+12}" rx="3" fill="{P["panel"]}" stroke="{P["red"]}" stroke-width="{3*k:.1f}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{Q*0.9:.1f}" fill="none" stroke="{P["red"]}" stroke-width="{2.4*k:.1f}"/>')
    pts=[(-54,-52),(-26,-22),(26,-22),(54,-52),(60,16),(26,52),(14,64),(-14,64),(-26,52),(-60,16)]
    o.append('<polygon points="'+' '.join(f'{cx+x*u*1.35:.1f},{cy+y*u*1.35:.1f}' for x,y in pts)+f'" fill="{P["ink"]}"/>')
    o.append(f'<circle cx="{cx+24*u*1.35:.1f}" cy="{cy+0*u*1.35:.1f}" r="{8*u*1.35:.1f}" fill="{P["panel"]}"/>')
    o.append(f'<path d="M{cx-38*u*1.35:.1f} {cy-14*u*1.35:.1f}L{cx-10*u*1.35:.1f} {cy+14*u*1.35:.1f}" stroke="{P["panel"]}" stroke-width="{6*u*1.35:.1f}" stroke-linecap="round"/>')
def bloques(linea,doc=False):
    b,_=escribe_p(linea,doc=doc)
    return b
def unidades(bl):
    unid=[]
    for b in bl:
        if b.get('punt'):
            if unid: unid[-1].append(b)
            else: unid.append([b])
        elif unid and not unid[-1][-1].get('punt') and ((unid[-1][0].get('_pal') is not None and unid[-1][0].get('_pal')==b.get('_pal')) or unid[-1][-1].get('lig')): unid[-1].append(b)
        else: unid.append([b])
    return unid
def filas_de(bl,sangria):
    WP=.46*BW; cap=POR*BW; filas=[]; cur=[]; u=sangria*BW; ind=[sangria]
    for un in unidades(bl):
        w=sum(WP if b.get('punt') else BW for b in un)
        if cur and u+w>cap+1: filas.append((ind[-1],cur)); cur=[]; u=0; ind.append(0)
        cur+=un; u+=w
    if cur: filas.append((ind[-1],cur))
    return filas
def fila(o,x0,y0,bl):
    WP=.46*BW; x=x0; pos=[]
    for b in bl: pos.append(x); x+=WP if b.get('punt') else BW
    for i,b in enumerate(bl):
        if b.get('punt'): marca(o,pos[i]+WP/2,y0,b['punt'],Q); continue
        S.E.bloque(o,pos[i],y0,b,Q,P)
    for i,b in enumerate(bl[:-1]):
        if b.get('punt') or bl[i+1].get('punt'): continue
        l=b.get('lig'); R=28*k
        if l=='alta': S.E.ligadura_central(o,pos[i]+Q+R-2,pos[i+1]+Q-R+2,y0+Q,P,k)
        elif l=='baja': S.E.ligadura_palabra(o,pos[i]+Q,pos[i+1]+Q,y0+2*Q+4,P,k)
    i=0
    while i<len(bl):
        if bl[i].get('arc') and not bl[i].get('punt'):
            j=i
            while j+1<len(bl) and bl[j].get('arc') and bl[j].get('arcnext'): j+=1
            xa,xb=pos[i]+4,pos[j]+2*Q-4
            o.append(f'<path d="M{xa} {y0-14} Q{(xa+xb)/2} {y0-34} {xb} {y0-14}" fill="none" stroke="{P["red"]}" stroke-width="3"/>'); i=j+1
        else: i+=1
    return x
def pagina(salida,titulo,secciones,pie):
    RH=2*Q+44; W=2*MX+POR*BW; o=[]; y=MX; cuerpo=[]
    ancho=POR*BW
    # título
    huso(cuerpo,MX,MX+ancho,y,14); y+=34
    sello_casa(cuerpo,MX+8,y+4); 
    tb=bloques(titulo); xt=MX+2*Q+40
    fila(cuerpo,xt,y+4+0,tb); y+=2*Q+30
    huso(cuerpo,MX,MX+ancho,y,14); y+=44
    for cab,paras in secciones:
        huso(cuerpo,MX,MX+2*BW,y,10); y+=28
        fila(cuerpo,MX,y,bloques(cab)); y+=RH
        for linea,ult in paras:
            fl=filas_de(bloques(linea,doc=ult),1 if linea is paras[0][0] else 0) if False else None
        for n,(linea,ult) in enumerate(paras):
            for ind,bl in filas_de(bloques(linea,doc=ult),1 if n==0 else 0):
                fila(cuerpo,MX+ind*BW,y,bl); y+=RH
        y+=20
    # pie
    y+=10; huso(cuerpo,MX+ancho/2-BW,MX+ancho/2+BW,y,5); y+=20
    fila(cuerpo,MX+ancho/2-BW/2,y,bloques(pie)); y+=RH
    H=int(y+MX)
    o=S.svg(W,H); o.append('<g filter="url(#rough)">'); o+=cuerpo; o.append('</g></svg>')
    open(salida,'w').write('\n'.join(o)); return W,H
if __name__=='__main__':
    sec=[('nrath Kravenor krevan',[('il-or nrath a-skolv, il-or nrath: nrath Kravenor krevan.',False),('Dravaskor Kravenor thosk-tha-s-v.',False)]),
         ('nrathvorl thar thrast',[('dok-vrek-il-or nrath a-skolv, a-skolv-or nrath: nrathvorl thar thrast.',False),('threlkav tharthrel thosk-r-vr.',True)])]
    print(pagina(str(R.LAMINAS / 'pagina_demo.svg'),'Kravenor nrath',sec,'il'))
    S.png(str(R.LAMINAS / 'pagina_demo.svg'),str(R.LAMINAS / 'pagina_demo.png'))
