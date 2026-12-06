#!/usr/bin/env python3
"""Escritura cursiva del Kravkhel (v3.85). Cada bloque se escribe de una pasada, en una fila, sobre un hilo:
entrada (rol SW / multiplicador) · 6 marcas de ranura · cola (tiempo NE, modal M) · salida (aspecto SE) · banda de derivación debajo.
Sin sello (la cursiva no lleva control)."""
import kravkhel_rutas as R
import sys,re
import kravkhel_estampa as S, kravkhel_bloques as K
from kravkhel_estilo2 import forma
from kravkhel_puntua import escribe_p, ROT
P=S.P
PITCH=10; X0=14; XT=X0+6*PITCH+2; CW=100   # ancho de celda en unidades
def trazo(o,t,x,y,s,ink):
    w=1.9*s
    if t==1: o.append(f'<path d="M{x-3.2*s:.1f} {y-8*s:.1f}H{x+3.2*s:.1f}" stroke="{ink}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    elif t==2: o.append(f'<path d="M{x:.1f} {y-8*s:.1f}V{y+8*s:.1f}" stroke="{ink}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    elif t==3: o.append(f'<path d="M{x-3.4*s:.1f} {y+7.5*s:.1f}L{x+3.4*s:.1f} {y-7.5*s:.1f}" stroke="{ink}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    elif t==4: o.append(f'<path d="M{x-3.4*s:.1f} {y-7.5*s:.1f}L{x+3.4*s:.1f} {y+7.5*s:.1f}" stroke="{ink}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
    elif t==5: o.append(f'<path d="M{x-3.6*s:.1f} {y+8*s:.1f}H{x+3.6*s:.1f}" stroke="{ink}" stroke-width="{3.8*s:.1f}" stroke-linecap="round"/>')
def celda(o,x,y,b,s,ink):
    """dibuja un bloque en cursiva; (x,y)=inicio del hilo. devuelve x final"""
    c=b['c']; num=b.get('num') or c[:2]=='20'
    xe=x+(XT+14)*s
    o.append(f'<path d="M{x:.1f} {y:.1f}H{xe:.1f}" stroke="{ink}" stroke-width="{1.5*s:.1f}" stroke-linecap="round"/>')
    for i in range(6):
        if int(c[i]): trazo(o,int(c[i]),x+(X0+i*PITCH+PITCH/2)*s,y,s,ink)
    sw=b.get('sw',0)
    if sw:   # entrada, bajo el hilo
        ex=x+6*s
        if b.get('num'):
            for i in range(sw): o.append(f'<circle cx="{ex+(i%2)*5*s:.1f}" cy="{y+9*s+(i//2)*5*s:.1f}" r="{1.9*s:.1f}" fill="{ink}"/>')
        elif sw==1: o.append(f'<path d="M{ex-3*s:.1f} {y-8*s:.1f}H{ex+3*s:.1f}V{y+8*s:.1f}" fill="none" stroke="{ink}" stroke-width="{1.9*s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')   # Γ
        elif sw==2: o.append(f'<path d="M{ex-3*s:.1f} {y-8*s:.1f}V{y+8*s:.1f}H{ex+3*s:.1f}" fill="none" stroke="{ink}" stroke-width="{1.9*s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')   # L
        elif sw==3: o.append(f'<path d="M{ex-3*s:.1f} {y-8*s:.1f}V{y+8*s:.1f}M{ex-3*s:.1f} {y:.1f}H{ex+3*s:.1f}" fill="none" stroke="{ink}" stroke-width="{1.9*s:.1f}" stroke-linecap="round"/>')   # ⊢
        elif sw==4: o.append(f'<path d="M{ex-5*s:.1f} {y:.1f}A{5*s:.1f} {6*s:.1f} 0 0 1 {ex+5*s:.1f} {y:.1f}" fill="none" stroke="{ink}" stroke-width="{2.6*s:.1f}" stroke-linecap="round"/>')   # cúpula
    ne=b.get('ne',0); m=b.get('m',0)
    for i in range(ne): o.append(f'<path d="M{x+(XT+3*i)*s+2*s:.1f} {y-9*s:.1f}l1.2 -6" stroke="{ink}" stroke-width="{1.9*s:.1f}" stroke-linecap="round"/>')
    for i in range(m): o.append(f'<circle cx="{x+(XT+4*i)*s+2*s:.1f}" cy="{y+10*s:.1f}" r="{1.8*s:.1f}" fill="{ink}"/>')
    se=b.get('se',0)
    if se: o.append(f'<path d="M{xe-5*s:.1f} {y:.1f}q{4*s:.1f} {(-9 if se==1 else 9)*s:.1f} {9*s:.1f} {(-6 if se==1 else 6)*s:.1f}" fill="none" stroke="{ink}" stroke-width="{1.9*s:.1f}" stroke-linecap="round"/>')
    if b.get('band'):
        code=K.BANDA[b['band']][0]; cs=[code//100,(code//10)%10,code%10]
        for i,t in enumerate(cs): forma(o,t,x+(X0+10+i*12)*s,y+24*s,3.3*s,P)
    return xe
def punto(o,x,y,tipo,s,ink):
    h=11*s; sw=1.9*s
    if tipo=='pausa':
        o.append(f'<path d="M{x:.1f} {y-h:.1f}V{y+h:.1f}M{x-3*s:.1f} {y-3*s:.1f}h{6*s:.1f}M{x-3*s:.1f} {y+3*s:.1f}h{6*s:.1f}" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/>')
    elif tipo=='fin':
        o.append(f'<path d="M{x-3*s:.1f} {y-h:.1f}V{y+h:.1f}M{x+3*s:.1f} {y-h:.1f}V{y+h:.1f}" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/>')
    elif tipo=='preg':
        o.append(f'<path d="M{x:.1f} {y-h:.1f}V{y+h:.1f}" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{4.5*s:.1f}" fill="none" stroke="{ink}" stroke-width="{sw}"/>')
    elif tipo=='cita':
        o.append(f'<path d="M{x:.1f} {y-h:.1f}V{y+h:.1f}" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round"/><circle cx="{x-5*s:.1f}" cy="{y:.1f}" r="{1.9*s:.1f}" fill="{ink}"/><circle cx="{x+5*s:.1f}" cy="{y:.1f}" r="{1.9*s:.1f}" fill="{ink}"/>')
    elif tipo=='doc':
        o.append(f'<path d="M{x:.1f} {y-h:.1f}V{y+h:.1f}" stroke="{ink}" stroke-width="{sw*1.4}"/><path d="M{x-4*s:.1f} {y-h:.1f}l{4*s:.1f} {-4*s:.1f}l{4*s:.1f} {4*s:.1f}l{-4*s:.1f} {4*s:.1f}z" fill="{ink}"/>')
def render(parrafos,salida,s=1.4,ancho=1700,titulo=''):
    ink=P['ink']; filas=[]
    for p in parrafos:
        unid=[]
        for b in p['bloques']:
            if b.get('punt'):
                if unid: unid[-1].append(b)
                else: unid.append([b])
            elif unid and not unid[-1][-1].get('punt') and ((unid[-1][0].get('_pal') is not None and unid[-1][0].get('_pal')==b.get('_pal')) or unid[-1][-1].get('lig')): unid[-1].append(b)
            else: unid.append([b])
        cur=[];u=0
        for un in unid:
            w=sum(18*s if b.get('punt') else (XT+14)*s+6*s for b in un)+14*s
            if cur and u+w>ancho-60: filas.append((p['t'],cur)); cur=[];u=0
            cur+=un; u+=w
        if cur: filas.append((p['t'],cur))
    RH=88*s; W=ancho; nt=len({f[0] for f in filas}); H=int(150+len(filas)*RH+nt*60+80)
    o=S.svg(W,H); tx=[f'<text x="20" y="28" fill="{P["txt"]}" font-size="20" font-family="Georgia,serif">{titulo}</text>']
    o.append('<g filter="url(#rough)">'); last=None; nb=0; ycur=0
    for r,(t,bl) in enumerate(filas):
        if t!=last: ycur=(ycur+RH+56 if r else 150)
        else: ycur+=RH
        y=ycur
        if t!=last: tx.append(f'<text x="20" y="{y-50*s}" fill="{P["red"]}" font-size="20" font-family="Georgia,serif" font-style="italic">{t}</text>'); last=t
        x=30; prev=None
        i=0
        while i<len(bl):
            b=bl[i]
            if b.get('punt'):
                punto(o,x+6*s,y,b['punt'],s,ink); x+=18*s; prev=None; i+=1; continue
            xs=x
            xe=celda(o,x,y,b,s,ink); nb+=1
            nxt=bl[i+1] if i+1<len(bl) else None
            if nxt and not nxt.get('punt') and (b.get('lig') or (b.get('_pal') and b.get('_pal')==nxt.get('_pal'))):
                if b.get('lig')=='alta': o.append(f'<path d="M{xe:.1f} {y:.1f}q{3*s:.1f} {-12*s:.1f} {6*s:.1f} 0" fill="none" stroke="{ink}" stroke-width="{1.5*s:.1f}"/>')
                else: o.append(f'<path d="M{xe:.1f} {y:.1f}h{6*s:.1f}" stroke="{ink}" stroke-width="{1.5*s:.1f}"/>')
                x=xe+6*s
            else: x=xe+14*s
            if b.get('arc'): o.append(f'<path d="M{xs+4*s:.1f} {y-17*s:.1f}q{(xe-xs)/2:.1f} {-8*s:.1f} {xe-xs-8*s:.1f} 0" fill="none" stroke="{P["red"]}" stroke-width="{2*s:.1f}"/>')
            tx.append(f'<text x="{(xs+xe)/2:.1f}" y="{y+44*s:.1f}" fill="{P["txt"]}" font-size="14" text-anchor="middle" font-family="Georgia,serif">{b["w"]}</text>')
            i+=1
    o.append('</g>'); o+=tx; o.append('</svg>'); open(salida,'w').write('\n'.join(o)); return nb,len(filas),H
if __name__=='__main__':
    from kravkhel_textos import T
    from punt_demo_rotulo import rotulo
    for n,(t,ls) in enumerate(T.items(),2):
        par=[]
        for i,l in enumerate(ls):
            b,lag=escribe_p(l,doc=(i==len(ls)-1))
            for x in b:
                if not x.get('punt'): x['w']=rotulo(x)
            par.append(dict(t=l,bloques=b))
        nb,nf,H=render(par,str(R.LAMINAS / f'cursiva{n}.svg'),titulo=t+' · cursiva')
        S.png(str(R.LAMINAS / f'cursiva{n}.svg'),str(R.LAMINAS / f'cursiva{n}.png')); print(n,nb,'bloques',nf,'filas',H)
