#!/usr/bin/env python3
"""Renderizador de textos en bloques cuadrantales (§9, §14.7). Reutiliza kravkhel_sello.py y kravkhel_glifos_dibujar.py.
Un bloque = dict(w=etiqueta, c=codigo NW, ne=0-3, m=0-4, se=0-2, sw=0-4 | multiplicador si num=True,
                 band=sufijo|None, num=False, arc=False, lig=None|'alta'|'baja', gap=bool)
Uso: from kravkhel_bloques import render, sello_bloque"""
import kravkhel_rutas as R
import sys,math

import kravkhel_glifos_dibujar as D
from kravkhel_sello import sello, nwp
ink,dim,pur,bg=D.ink,D.dim,D.pur,D.bg; acc='#c9a24a'
BANDA={}
for l in open(str(R.GLIFOS / 'banda_derivacion.txt')):
    p=l.split('#')[0].split()
    if len(p)==3: BANDA[p[0]]=(int(p[1]),int(p[2]))
def sello_bloque(b):
    beta=BANDA[b['band']][1] if b.get('band') else 0
    return sello(b['c'],b.get('ne',0),b.get('se',0),b.get('sw',0),beta,b.get('m',0))
def forma(o,t,cx,cy,r):
    if t==1: o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.65}" fill="{ink}"/>')
    elif t==2: o.append(f'<path d="M{cx-r} {cy}H{cx+r}M{cx} {cy-r}V{cy+r}" stroke="{ink}" stroke-width="2.6" fill="none"/>')
    elif t==3: o.append(f'<polygon points="{cx},{cy-r} {cx+r},{cy+r*0.8} {cx-r},{cy+r*0.8}" fill="none" stroke="{ink}" stroke-width="2"/>')
    elif t==4: o.append(f'<rect x="{cx-r*0.8}" y="{cy-r*0.8}" width="{r*1.6}" height="{r*1.6}" fill="none" stroke="{ink}" stroke-width="2"/>')
def dibuja(o,x0,y0,b,Q):
    k=Q/96; c=b['c']; num=b.get('num'); ne=b.get('ne',0); m=b.get('m',0); se=b.get('se',0); sw=b.get('sw',0)
    o.append(f'<rect x="{x0-4}" y="{y0-4}" width="{2*Q+8}" height="{2*Q+8}" rx="5" fill="none" stroke="#3a3733" stroke-width="1.6"/>')
    cw,ch=(Q-18*k)/2,(Q-18*k)/3
    for i in range(6):
        cx=x0+(i%2)*cw+cw/2; cy=y0+(i//2)*ch+ch/2
        o.append(f'<rect x="{cx-cw/2}" y="{cy-ch/2}" width="{cw}" height="{ch}" fill="none" stroke="{pur if i<2 else "#2c2a27"}" stroke-width="{1.6 if i<2 else 1}"/>')
        if int(c[i]): D.trazo(o,int(c[i]),cx,cy,5.6*k*1.2)
    for qx,qy in ((x0+Q,y0),(x0,y0+Q),(x0+Q,y0+Q)):
        o.append(f'<rect x="{qx}" y="{qy}" width="{Q}" height="{Q}" fill="none" stroke="#2c2a27" stroke-width="1"/>')
    if ne: D.trazo(o,ne,x0+Q*1.3,y0+Q*0.34,18*k)
    if m:
        mx,my=x0+Q+Q*0.52,y0+Q*0.6
        o.append(f'<rect x="{mx}" y="{my}" width="{24*k}" height="{24*k}" fill="none" stroke="#2c2a27" stroke-width="1.2"/>')
        forma(o,m,mx+12*k,my+12*k,7*k)
    if se:
        fx,fy=x0+Q*1.5-13*k,y0+Q*1.5-6*k; s=38*k
        o.append(f'<rect x="{fx}" y="{fy}" width="{s}" height="{s}" fill="none" stroke="{ink}" stroke-width="2"/>')
        for i in range(4):
            if se==1: yy=fy+s*0.19+i*s*0.21; o.append(f'<line x1="{fx+4*k}" y1="{yy}" x2="{fx+s-4*k}" y2="{yy}" stroke="{ink}" stroke-width="1.3"/>')
            else: xx=fx+s*0.19+i*s*0.21; o.append(f'<line x1="{xx}" y1="{fy+4*k}" x2="{xx}" y2="{fy+s-4*k}" stroke="{ink}" stroke-width="1.3"/>')
    if num and sw:
        bx,by=x0+Q/2-20*k,y0+Q*1.5-20*k; s=18*k; g=4*k
        o.append(f'<rect x="{bx-g}" y="{by-g}" width="{2*s+3*g}" height="{2*s+3*g}" fill="none" stroke="#2c2a27" stroke-width="1.2"/>')
        for i in range(sw):
            o.append(f'<rect x="{bx+(i%2)*(s+g)}" y="{by+(i//2)*(s+g)}" width="{s}" height="{s}" fill="{ink}"/>')
    elif sw in (1,2,3):
        cx,cy=x0+Q/2-8*k,y0+Q*1.5-18*k
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+36*k}" stroke="{ink}" stroke-width="4.2"/>')
        if sw==1: o.append(f'<line x1="{cx-2}" y1="{cy}" x2="{cx+20*k}" y2="{cy}" stroke="{ink}" stroke-width="4.2"/>')
        elif sw==2: o.append(f'<line x1="{cx-2}" y1="{cy+36*k}" x2="{cx+20*k}" y2="{cy+36*k}" stroke="{ink}" stroke-width="4.2"/>')
        else: o.append(f'<line x1="{cx}" y1="{cy+18*k}" x2="{cx+20*k}" y2="{cy+18*k}" stroke="{ink}" stroke-width="4.2"/>')
    elif sw==4:
        cx=x0+Q/2; cy=y0+Q*1.5+14*k; r=22*k
        o.append(f'<path d="M{cx-r} {cy+6*k} A{r} {r} 0 0 1 {cx+r} {cy+6*k} Z" fill="none" stroke="{ink}" stroke-width="4.2" stroke-linejoin="miter"/>')
    s_=sello_bloque(b); cx,cy=x0+Q,y0+Q; R=13*k
    o.append(f'<rect x="{cx-20*k}" y="{cy-20*k}" width="{40*k}" height="{40*k}" fill="{bg}" stroke="{pur}" stroke-width="1.8"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{ink}" stroke-width="1.8"/>')
    for i in range(s_):
        a=math.radians(i*60-90); o.append(f'<circle cx="{cx+R*math.cos(a):.1f}" cy="{cy+R*math.sin(a):.1f}" r="{2.8*k}" fill="{ink}"/>')
    if b.get('band'):
        code=BANDA[b['band']][0]; cs=[code//100,(code//10)%10,code%10]; bw=22*k
        bx=x0+Q-1.5*bw; by=y0+2*Q+10
        for i,t in enumerate(cs):
            cxx=bx+i*bw+bw/2
            o.append(f'<rect x="{cxx-bw/2}" y="{by}" width="{bw}" height="{bw}" fill="none" stroke="#2c2a27" stroke-width="1.3"/>')
            forma(o,t,cxx,by+bw/2,bw*0.31)
    return s_
def render(parrafos,salida,Q=72,POR=9,titulo=''):
    BW=2*Q+26; RH=2*Q+150
    filas=[]
    for p in parrafos:
        cur=[]
        for b in p['bloques']:
            cur.append(b)
            if len(cur)==POR: filas.append((p['t'],cur)); cur=[]
        if cur: filas.append((p['t'],cur))
    W=40+POR*BW; H=100+len(filas)*RH
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif"><rect width="100%" height="100%" fill="{bg}"/>']
    T=lambda x,y,t,s=12,c=dim,a='middle':o.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{s}" text-anchor="{a}">{t}</text>')
    T(20,28,titulo,15,ink,'start')
    tabla=[]; last=None
    for r,(t,bl) in enumerate(filas):
        y0=122+r*RH
        if t!=last: T(20,y0-84,t,14,acc,'start'); last=t
        pos=[]
        for i,b in enumerate(bl):
            x0=30+i*BW; pos.append(x0)
            s=dibuja(o,x0,y0,b,Q); b['sello']=s; tabla.append((b['w'],b['c'],b.get('band'),s))
            T(x0+Q,y0+2*Q+58,b['w'],13,ink)
        for i,b in enumerate(bl[:-1]):
            l=b.get('lig')
            if l=='alta': o.append(f'<line x1="{pos[i]-4}" y1="{y0-10}" x2="{pos[i+1]+2*Q+4}" y2="{y0-10}" stroke="{pur}" stroke-width="5"/>'.replace(f'x1="{pos[i]-4}"',f'x1="{pos[i]+Q}"').replace(f'x2="{pos[i+1]+2*Q+4}"',f'x2="{pos[i+1]+Q}"'))
            elif l=='baja': o.append(f'<line x1="{pos[i]+Q}" y1="{y0+2*Q+4}" x2="{pos[i+1]+Q}" y2="{y0+2*Q+4}" stroke="{acc}" stroke-width="5"/>')
        # arcos de nombre
        i=0
        while i<len(bl):
            if bl[i].get('arc'):
                j=i
                while j+1<len(bl) and bl[j].get('arc') and bl[j].get('arcnext'): j+=1
                xa,xb=pos[i]+4,pos[j]+2*Q-4
                o.append(f'<path d="M{xa} {y0-18} Q{(xa+xb)/2} {y0-48} {xb} {y0-18}" fill="none" stroke="{acc}" stroke-width="3"/>')
                i=j+1
            else: i+=1
    o.append('</svg>'); open(salida,'w').write('\n'.join(o)); return tabla
