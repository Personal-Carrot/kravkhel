#!/usr/bin/env python3
"""Prototipo de estilo (v3.58 candidata): trazos macizos, sello grande y legible, ligaduras anchas.
Compara sello viejo / A (puntos fuera del aro + muesca de inicio) / B (puntos como dado dentro del aro)."""
import sys,math

from kravkhel_sello import sello
import kravkhel_bloques as K
ink='#efe7d6'; pur='#9a78c4'; bg='#1b1a19'; acc='#d4aa4f'; panel='#24221f'; dim='#8a8378'
def trazo(o,t,cx,cy,r,w):
    c=f'stroke="{ink}" stroke-width="{w}" stroke-linecap="square" fill="none" stroke-linejoin="miter"'
    if t==1:o.append(f'<line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}" {c}/>')
    elif t==2:o.append(f'<line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}" {c}/>')
    elif t==3:o.append(f'<line x1="{cx-r*.8}" y1="{cy+r*.8}" x2="{cx+r*.8}" y2="{cy-r*.8}" {c}/>')
    elif t==4:o.append(f'<line x1="{cx-r*.8}" y1="{cy-r*.8}" x2="{cx+r*.8}" y2="{cy+r*.8}" {c}/>')
    elif t==5:o.append(f'<polyline points="{cx-r*.85},{cy+r*.6} {cx-r*.2},{cy-r*.6} {cx+r*.2},{cy+r*.6} {cx+r*.85},{cy-r*.6}" stroke="{ink}" stroke-width="{w*.8}" stroke-linecap="butt" fill="none" stroke-linejoin="miter"/>')
def sello_dibujo(o,cx,cy,v,k,estilo):
    S=30*k
    o.append(f'<rect x="{cx-S}" y="{cy-S}" width="{2*S}" height="{2*S}" fill="{bg}" stroke="{pur}" stroke-width="{3*k}"/>')
    if estilo=='A':
        R=15*k; o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{ink}" stroke-width="{4*k}"/>')
        o.append(f'<polygon points="{cx},{cy-R-9*k} {cx-3.2*k},{cy-R-14.5*k} {cx+3.2*k},{cy-R-14.5*k}" fill="{pur}"/>')  # muesca de inicio (12 h)
        for i in range(6):
            a=math.radians(i*60-90); px=cx+(R+11*k)*math.cos(a); py=cy+(R+11*k)*math.sin(a)
            if i<v: o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{4.6*k}" fill="{ink}"/>')
            else: o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{1.3*k}" fill="#4a463f"/>')
    else:
        R=24*k; o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{ink}" stroke-width="{3.4*k}"/>')
        d=11*k; P={1:[(0,0)],2:[(-d,-d),(d,d)],3:[(-d,-d),(0,0),(d,d)],4:[(-d,-d),(d,-d),(-d,d),(d,d)],5:[(-d,-d),(d,-d),(0,0),(-d,d),(d,d)],6:[(-d,-d),(d,-d),(-d,0),(d,0),(-d,d),(d,d)]}
        for dx,dy in P.get(v,[]): o.append(f'<circle cx="{cx+dx*(0.8 if v==6 else 1)}" cy="{cy+dy}" r="{4.6*k}" fill="{ink}"/>')
def bloque(o,x0,y0,b,Q,estilo):
    k=Q/96; c=b['c']; ne=b.get('ne',0); se=b.get('se',0); sw=b.get('sw',0); num=b.get('num')
    o.append(f'<rect x="{x0-5}" y="{y0-5}" width="{2*Q+10}" height="{2*Q+10}" rx="4" fill="{panel}" stroke="#5a554c" stroke-width="{2.4*k}"/>')
    o.append(f'<path d="M{x0+Q} {y0}V{y0+2*Q}M{x0} {y0+Q}H{x0+2*Q}" stroke="#3a3733" stroke-width="{1.2*k}"/>')
    cw,ch=(Q-14*k)/2,(Q-14*k)/3
    for i in range(6):
        cx=x0+(i%2)*cw+cw/2+4*k; cy=y0+(i//2)*ch+ch/2+4*k
        o.append(f'<rect x="{cx-cw/2}" y="{cy-ch/2}" width="{cw}" height="{ch}" fill="{"#2e2540" if i<2 else "none"}" stroke="{pur if i<2 else "#3a3733"}" stroke-width="{1.4*k}"/>')
        if int(c[i]): trazo(o,int(c[i]),cx,cy,min(cw,ch)*0.36,6.2*k)
    if ne: trazo(o,ne,x0+Q*1.4,y0+Q*0.4,22*k,9*k)
    if se:
        fx,fy=x0+Q*1.5-17*k,y0+Q*1.5-6*k; s=44*k
        o.append(f'<rect x="{fx}" y="{fy}" width="{s}" height="{s}" fill="none" stroke="{ink}" stroke-width="{3*k}"/>')
        for i in range(4):
            if se==1: yy=fy+s*.18+i*s*.215; o.append(f'<line x1="{fx+5*k}" y1="{yy}" x2="{fx+s-5*k}" y2="{yy}" stroke="{ink}" stroke-width="{2*k}"/>')
            else: xx=fx+s*.18+i*s*.215; o.append(f'<line x1="{xx}" y1="{fy+5*k}" x2="{xx}" y2="{fy+s-5*k}" stroke="{ink}" stroke-width="{2*k}"/>')
    if num and sw:
        bx,by=x0+Q/2-24*k,y0+Q*1.5-24*k; s=21*k; g=5*k
        for i in range(sw): o.append(f'<rect x="{bx+(i%2)*(s+g)}" y="{by+(i//2)*(s+g)}" width="{s}" height="{s}" fill="{ink}"/>')
    elif sw in (1,2,3):
        cx,cy=x0+Q/2-10*k,y0+Q*1.5-22*k; w=7*k
        c2=f'stroke="{ink}" stroke-width="{w}" stroke-linecap="square"'
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+44*k}" {c2}/>')
        yy={1:cy,2:cy+44*k,3:cy+22*k}[sw]; o.append(f'<line x1="{cx}" y1="{yy}" x2="{cx+26*k}" y2="{yy}" {c2}/>')
    elif sw==4:
        cx=x0+Q/2; cy=y0+Q*1.5+18*k; r=26*k
        o.append(f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy} Z" fill="none" stroke="{ink}" stroke-width="{6*k}" stroke-linejoin="miter"/>')
    v=K.sello_bloque(b); sello_dibujo(o,x0+Q,y0+Q,v,k,estilo)
    return v
def fila(o,x0,y0,bl,Q,estilo,rot=None):
    BW=2*Q+26
    for i,b in enumerate(bl):
        bloque(o,x0+i*BW,y0,b,Q,estilo)
        o.append(f'<text x="{x0+i*BW+Q}" y="{y0+2*Q+30}" fill="{ink}" font-size="13" text-anchor="middle" font-family="sans-serif">{b["w"]}</text>')
def ligadura(o,xa,xb,y,alta=True,k=1):
    h=11*k
    o.append(f'<rect x="{xa}" y="{y-h/2}" width="{xb-xa}" height="{h}" fill="{pur if alta else acc}"/>')
    for x in (xa,xb): o.append(f'<rect x="{x-3*k}" y="{y-h/2-3*k}" width="{6*k}" height="{h+6*k}" fill="{pur if alta else acc}"/>')
