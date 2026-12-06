#!/usr/bin/env python3
"""Pieles de estilo medieval para los bloques (geometría fija, solo cambia el dibujo). Sello B (cara de dado)."""
import sys,math

import kravkhel_bloques as K
PAL={
 'pergamino':dict(bg='#d9cba8',panel='#e8dcc0',ink='#2b1f14',faint='#9a8a68',fam='#d8b9a2',fam_line='#8e2a1e',red='#8e2a1e',redd='#5e1710',cream='#f1e6c9',alta='#8e2a1e',baja='#9a6b1f',sombra=None,txt='#2b1f14',gold='#8e2a1e'),
 'estampa':dict(fw=1.5,bg='#d9cba8',panel='#e6d9bb',ink='#1f1710',faint='#a39270',fam='#dcc3ad',fam_line='#8e2a1e',red='#9a2a1c',redd='#5e1710',cream='#f1e6c9',alta='#9a2a1c',baja='#1f1710',sombra=None,txt='#1f1710',gold='#9a2a1c',e=0.8,rayo=True,tinta=True),
 'piedra':dict(bg='#1d1f22',panel='#2c2f33',ink='#e4dfd0',faint='#55595f',fam='#3b3347',fam_line='#a58bd0',red='#7a2b24',redd='#3d120e',cream='#efe6cf',alta='#a58bd0',baja='#c9a24a',sombra='#0c0d0e',txt='#e4dfd0',gold='#c9a24a'),
}
def huso(o,x1,y1,x2,y2,w,P):
    dx,dy=x2-x1,y2-y1; L=math.hypot(dx,dy) or 1; nx,ny=-dy/L*w/2,dx/L*w/2
    mx,my=(x1+x2)/2,(y1+y2)/2; e=P.get('e',0.42)
    pts=[(x1+nx*e,y1+ny*e),(mx+nx,my+ny),(x2+nx*e,y2+ny*e),(x2-nx*e,y2-ny*e),(mx-nx,my-ny),(x1-nx*e,y1-ny*e)]
    s=' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    if P['sombra']: o.append(f'<polygon points="{" ".join(f"{x+1.6:.1f},{y+1.6:.1f}" for x,y in pts)}" fill="{P["sombra"]}"/>')
    o.append(f'<polygon points="{s}" fill="{P["ink"]}"/>')
def trazo(o,t,cx,cy,r,w,P):
    if t==1: huso(o,cx-r,cy,cx+r,cy,w,P)
    elif t==2: huso(o,cx,cy-r,cx,cy+r,w,P)
    elif t==3: huso(o,cx-r*.8,cy+r*.8,cx+r*.8,cy-r*.8,w,P)
    elif t==4: huso(o,cx-r*.8,cy-r*.8,cx+r*.8,cy+r*.8,w,P)
    elif t==5 and P.get('rayo'):
        a_,b_=r*1.12,r*0.85
        pts=[(-a_,.55*b_),(.1*a_,-1.0*b_),(.0,-.05*b_),(a_,-.55*b_),(-.1*a_,1.0*b_),(0,.05*b_)]
        o.append('<polygon points="'+' '.join(f'{cx+x:.1f},{cy+y:.1f}' for x,y in pts)+f'" fill="{P["ink"]}" stroke="{P["ink"]}" stroke-width="2.4" stroke-linejoin="miter"/>')
    elif t==5:
        a=[(cx-r*.85,cy+r*.6),(cx-r*.28,cy-r*.6),(cx+r*.28,cy+r*.6),(cx+r*.85,cy-r*.6)]
        for p,q in zip(a,a[1:]): huso(o,p[0],p[1],q[0],q[1],w*.95,P)
def sello_dado(o,cx,cy,v,k,P):
    R=28*k
    if P.get('tinta'):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{P["red"]}"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R-5*k}" fill="none" stroke="{P["panel"]}" stroke-width="{2.4*k}"/>')
        d=11*k; Q={1:[(0,0)],2:[(-d,-d),(d,d)],3:[(-d,-d),(0,0),(d,d)],4:[(-d,-d),(d,-d),(-d,d),(d,d)],5:[(-d,-d),(d,-d),(0,0),(-d,d),(d,d)],6:[(-d,-d),(d,-d),(-d,0),(d,0),(-d,d),(d,d)]}
        for dx,dy in Q.get(v,[]): o.append(f'<circle cx="{cx+dx*(0.78 if v==6 else 0.95)}" cy="{cy+dy*0.95}" r="{4.9*k}" fill="{P["panel"]}"/>')
        return
    if P['sombra']: o.append(f'<circle cx="{cx+1.8}" cy="{cy+1.8}" r="{R}" fill="{P["sombra"]}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{P["red"]}" stroke="{P["redd"]}" stroke-width="{2.4*k}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R-5*k}" fill="none" stroke="{P["cream"]}" stroke-width="{2.4*k}"/>')
    d=11*k; Q={1:[(0,0)],2:[(-d,-d),(d,d)],3:[(-d,-d),(0,0),(d,d)],4:[(-d,-d),(d,-d),(-d,d),(d,d)],5:[(-d,-d),(d,-d),(0,0),(-d,d),(d,d)],6:[(-d,-d),(d,-d),(-d,0),(d,0),(-d,d),(d,d)]}
    for dx,dy in Q.get(v,[]): o.append(f'<circle cx="{cx+dx*(0.78 if v==6 else 0.95)}" cy="{cy+dy*0.95}" r="{4.6*k}" fill="{P["cream"]}"/>')
def forma(o,t,cx,cy,r,P):
    ink=P['ink']
    if t==1: o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.65}" fill="{ink}"/>')
    elif t==2: o.append(f'<path d="M{cx-r} {cy}H{cx+r}M{cx} {cy-r}V{cy+r}" stroke="{ink}" stroke-width="{2.8*P.get('fw',1)}" fill="none"/>')
    elif t==3: o.append(f'<polygon points="{cx},{cy-r} {cx+r},{cy+r*0.8} {cx-r},{cy+r*0.8}" fill="none" stroke="{ink}" stroke-width="{2.2*P.get('fw',1)}"/>')
    elif t==4: o.append(f'<rect x="{cx-r*0.8}" y="{cy-r*0.8}" width="{r*1.6}" height="{r*1.6}" fill="none" stroke="{ink}" stroke-width="{2.2*P.get('fw',1)}"/>')
    elif t==5: o.append(f'<path d="M{cx-r*0.95} {cy-r*0.55}A{r*0.95} {r*0.95} 0 0 0 {cx+r*0.95} {cy-r*0.55}" fill="none" stroke="{ink}" stroke-width="{2.6*P.get('fw',1)}" stroke-linecap="round"/>')
    elif t==6: o.append(f'<polygon points="{cx},{cy-r*1.1} {cx+r*1.1},{cy} {cx},{cy+r*1.1} {cx-r*1.1},{cy}" fill="none" stroke="{ink}" stroke-width="{2.2*P.get('fw',1)}"/>')
def bloque(o,x0,y0,b,Q,P):
    k=Q/96; c=b['c']; ne=b.get('ne',0); m=b.get('m',0); se=b.get('se',0); sw=b.get('sw',0); num=b.get('num'); ink=P['ink']
    o.append(f'<rect x="{x0-6}" y="{y0-6}" width="{2*Q+12}" height="{2*Q+12}" rx="3" fill="{P["panel"]}" stroke="{ink}" stroke-width="{2.6*k}"/>')
    o.append(f'<rect x="{x0-1}" y="{y0-1}" width="{2*Q+2}" height="{2*Q+2}" fill="none" stroke="{P["faint"]}" stroke-width="{1*k}"/>')
    for (cx,cy) in ((x0-6,y0-6),(x0+2*Q+6,y0-6),(x0-6,y0+2*Q+6),(x0+2*Q+6,y0+2*Q+6)):
        o.append(f'<polygon points="{cx},{cy-5*k} {cx+5*k},{cy} {cx},{cy+5*k} {cx-5*k},{cy}" fill="{P["red"] if not P["sombra"] else P["gold"]}"/>')
    o.append(f'<path d="M{x0+Q} {y0}V{y0+2*Q}M{x0} {y0+Q}H{x0+2*Q}" stroke="{P["faint"]}" stroke-width="{1.2*k}"/>')
    cw,ch=(Q-14*k)/2,(Q-14*k)/3
    for i in range(6):
        cx=x0+(i%2)*cw+cw/2+4*k; cy=y0+(i//2)*ch+ch/2+4*k
        o.append(f'<rect x="{cx-cw/2}" y="{cy-ch/2}" width="{cw}" height="{ch}" fill="{P["fam"] if i<2 else "none"}" stroke="{P["fam_line"] if i<2 else P["faint"]}" stroke-width="{1.4*k}"/>')
        if int(c[i]): trazo(o,int(c[i]),cx,cy,min(cw*0.45,ch*0.5),8.4*k,P)
    if ne: trazo(o,ne,x0+Q*1.4,y0+Q*0.4,24*k,10*k,P)
    if m:
        mx,my=x0+Q+Q*0.52,y0+Q*0.6
        o.append(f'<rect x="{mx}" y="{my}" width="{24*k}" height="{24*k}" fill="none" stroke="{P["faint"]}" stroke-width="1.2"/>'); forma(o,m,mx+12*k,my+12*k,7*k,P)
    if se:
        fx,fy=x0+Q*1.5-17*k,y0+Q*1.5-6*k; s=44*k
        o.append(f'<rect x="{fx}" y="{fy}" width="{s}" height="{s}" fill="none" stroke="{ink}" stroke-width="{3*k}"/>')
        for i in range(4):
            if se==1: yy=fy+s*.18+i*s*.215; o.append(f'<line x1="{fx+5*k}" y1="{yy}" x2="{fx+s-5*k}" y2="{yy}" stroke="{ink}" stroke-width="{2.6*k}"/>')
            else: xx=fx+s*.18+i*s*.215; o.append(f'<line x1="{xx}" y1="{fy+5*k}" x2="{xx}" y2="{fy+s-5*k}" stroke="{ink}" stroke-width="{2.6*k}"/>')
    if num and sw:
        bx,by=x0+Q/2-24*k,y0+Q*1.5-24*k; s=21*k; g=5*k
        for i in range(sw): o.append(f'<rect x="{bx+(i%2)*(s+g)}" y="{by+(i//2)*(s+g)}" width="{s}" height="{s}" fill="{ink}"/>')
    elif sw in (1,2,3):
        cx,cy=x0+Q/2-10*k,y0+Q*1.5-22*k
        huso(o,cx,cy-2*k,cx,cy+46*k,7.5*k,P); yy={1:cy,2:cy+44*k,3:cy+22*k}[sw]; huso(o,cx-2*k,yy,cx+28*k,yy,7*k,P)
    elif sw==4:
        cx=x0+Q/2; cy=y0+Q*1.5+18*k; r=26*k
        o.append(f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy} Z" fill="none" stroke="{ink}" stroke-width="{6*k}" stroke-linejoin="miter"/>')
    v=K.sello_bloque(b); sello_dado(o,x0+Q,y0+Q,v,k,P)
    if b.get('band'):
        code=K.BANDA[b['band']][0]; cs=[code//100,(code//10)%10,code%10]; bw=30*k; bx=x0+Q-1.5*bw; by=y0+2*Q+12
        for i,t in enumerate(cs):
            cxx=bx+i*bw+bw/2
            o.append(f'<rect x="{cxx-bw/2}" y="{by}" width="{bw}" height="{bw}" fill="{P["panel"]}" stroke="{ink}" stroke-width="1.6"/>'); forma(o,t,cxx,by+bw/2,bw*0.34,P)
    return v
def ligadura(o,xa,xb,y,alta,P,k=1):
    col=P['alta'] if alta else P['baja']; h=10*k
    o.append(f'<rect x="{xa}" y="{y-h/2}" width="{xb-xa}" height="{h}" fill="{col}"/>')
    o.append(f'<line x1="{xa}" y1="{y}" x2="{xb}" y2="{y}" stroke="{P["panel"]}" stroke-width="1.2" stroke-dasharray="{5*k} {4*k}"/>')
    for x in (xa,xb): o.append(f'<circle cx="{x}" cy="{y}" r="{8*k}" fill="{col}" stroke="{P["ink"]}" stroke-width="1.6"/>')
def fila(o,x0,y0,bl,Q,P,etq=True):
    BW=2*Q+26
    for i,b in enumerate(bl):
        bloque(o,x0+i*BW,y0,b,Q,P)
        if etq: o.append(f'<text x="{x0+i*BW+Q}" y="{y0+2*Q+58}" fill="{P["txt"]}" font-size="13" text-anchor="middle" font-family="Georgia,serif">{b["w"]}</text>')

def ligadura_central(o,xa,xb,y,P,k=1):
    h=11*k; col=P['alta']
    o.append(f'<rect x="{xa}" y="{y-h/2}" width="{xb-xa}" height="{h}" fill="{col}"/>')
    for x in (xa,xb): o.append(f'<rect x="{x-3*k}" y="{y-h/2-3*k}" width="{6*k}" height="{h+6*k}" fill="{col}"/>')
def ligadura_palabra(o,xa,xb,y,P,k=1):
    h=9*k; col=P['baja']
    o.append(f'<rect x="{xa}" y="{y-h/2}" width="{xb-xa}" height="{h}" fill="{col}"/>')
    for x in (xa,xb): o.append(f'<circle cx="{x}" cy="{y}" r="{7*k}" fill="{col}"/>')
