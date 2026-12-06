#!/usr/bin/env python3
"""Puntuación dibujada (prototipo v3.69). Cinco marcas en tinta negra, de altura de bloque, simétricas bajo giro de 180°."""
import sys,re
import kravkhel_estampa as S
from kravkhel_escribano import escribe
P=S.P
MAPA={'.':'fin',',':'pausa',';':'pausa','?':'preg',':':'cita'}
ROT={'fin':'.','pausa':',','preg':'?','cita':':','doc':'⁂'}
def marca(o,xc,y0,tipo,Q):
    k=Q/96; H=2*Q; ink=P['ink']; bg=P['bg']
    t,b=y0+.08*H,y0+.92*H; cy=y0+Q
    def bar(x,w,a=t,c=b): o.append(f'<rect x="{x-w/2:.1f}" y="{a:.1f}" width="{w:.1f}" height="{c-a:.1f}" fill="{ink}"/>')
    if tipo=='pausa':
        bar(xc,8*k)   # barra completa; dos remates cortos cerca del centro, separados
        for y in (cy-.17*H-4*k,cy+.17*H-4*k): o.append(f'<rect x="{xc-17*k:.1f}" y="{y:.1f}" width="{34*k:.1f}" height="{8*k:.1f}" fill="{ink}"/>')
    elif tipo=='fin':
        bar(xc-13*k,12*k); bar(xc+13*k,12*k)
    elif tipo=='preg':
        bar(xc,8*k)
        o.append(f'<circle cx="{xc:.1f}" cy="{cy:.1f}" r="{21*k:.1f}" fill="{bg}" stroke="{ink}" stroke-width="{8*k:.1f}"/>')
    elif tipo=='cita':
        bar(xc,8*k)
        for dx in (-22*k,22*k): o.append(f'<circle cx="{xc+dx:.1f}" cy="{cy:.1f}" r="{9*k:.1f}" fill="{ink}"/>')
    elif tipo=='doc':
        bar(xc,14*k)
        for y in (t,b):
            o.append(f'<polygon points="{xc-17*k:.1f},{y:.1f} {xc:.1f},{y-17*k:.1f} {xc+17*k:.1f},{y:.1f} {xc:.1f},{y+17*k:.1f}" fill="{ink}"/>')
def escribe_p(linea,doc=False):
    out=[]; lag=[]
    for p in re.findall(r"[^\s.,;:?!—«»*]+|[.,;:?!]",linea):
        if p in MAPA: out.append({'punt':MAPA[p]}); continue
        b,l=escribe(p); out+=b; lag+=l
    if doc: out.append({'punt':'doc'})
    return out,lag
def render(parrafos,salida,Q=90,POR=8,titulo=''):
    BW=2*Q+26; RH=2*Q+200; k=Q/96; WP=.46*BW
    filas=[]
    for p in parrafos:
        # unidades: una palabra (bloques seguidos con la misma _pal) más las marcas que la siguen; nunca se parte una palabra entre filas
        unid=[]
        for b in p['bloques']:
            if b.get('punt'):
                if unid: unid[-1].append(b)
                else: unid.append([b])
            elif unid and not unid[-1][-1].get('punt') and ((unid[-1][0].get('_pal') is not None and unid[-1][0].get('_pal')==b.get('_pal')) or unid[-1][-1].get('lig')): unid[-1].append(b)
            else: unid.append([b])
        cur=[];u=0
        for un in unid:
            w=sum(WP if b.get('punt') else BW for b in un)
            if cur and u+w>POR*BW+1: filas.append((p['t'],cur)); cur=[];u=0
            cur+=un; u+=w
        if cur: filas.append((p['t'],cur))
    W=int(40+(POR+1)*BW); H=140+len(filas)*RH
    o=S.svg(W,H); tx=[f'<text x="20" y="28" fill="{P["txt"]}" font-size="20" font-family="Georgia,serif">{titulo}</text>']
    o.append('<g filter="url(#rough)">'); last=None
    for r,(t,bl) in enumerate(filas):
        y0=175+r*RH
        if t!=last: tx.append(f'<text x="20" y="{y0-72}" fill="{P["red"]}" font-size="26" font-family="Georgia,serif" font-style="italic">{t}</text>'); last=t
        x=30; pos=[]
        for b in bl:
            pos.append(x); x+=WP if b.get('punt') else BW
        for i,b in enumerate(bl):
            if b.get('punt'):
                marca(o,pos[i]+WP/2,y0,b['punt'],Q)
                tx.append(f'<text x="{pos[i]+WP/2}" y="{y0+2*Q+88}" fill="{P["red"]}" font-size="{round(Q/3)}" text-anchor="middle" font-family="Georgia,serif">{ROT[b["punt"]]}</text>')
                continue
            S.E.bloque(o,pos[i],y0,b,Q,P)
            tx.append(f'<text x="{pos[i]+Q}" y="{y0+2*Q+88}" fill="{P["txt"]}" font-size="{round(Q/3)}" text-anchor="middle" font-family="Georgia,serif">{b["w"]}</text>')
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
                o.append(f'<path d="M{xa} {y0-18} Q{(xa+xb)/2} {y0-46} {xb} {y0-18}" fill="none" stroke="{P["red"]}" stroke-width="4"/>')
                i=j+1
            else: i+=1
    o.append('</g>'); o+=tx; o.append('</svg>'); open(salida,'w').write('\n'.join(o))
