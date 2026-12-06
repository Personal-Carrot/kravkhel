#!/usr/bin/env python3
"""Prototipo de nombres opacos por fusión heráldica (piel estampa). Elemento = figura; nombre = 1-3 elementos en un escudo."""
import kravkhel_rutas as R
import sys,math

import kravkhel_estampa as S, kravkhel_estilo2 as E
P=S.P; ink=P['ink']; pan=P['panel']
def poly(o,pts,fill=ink): o.append('<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="{fill}"/>')
def fig(o,n,cx,cy,s):
    if n=='torre':
        o.append(f'<rect x="{cx-.5*s}" y="{cy-.25*s}" width="{s}" height="{.95*s}" fill="{ink}"/>')
        for i in range(3): o.append(f'<rect x="{cx-.5*s+i*.4*s}" y="{cy-.55*s}" width="{.2*s}" height="{.35*s}" fill="{ink}"/>')
        o.append(f'<path d="M{cx-.16*s} {cy+.7*s}V{cy+.25*s}A{.16*s} {.16*s} 0 0 1 {cx+.16*s} {cy+.25*s}V{cy+.7*s}Z" fill="{pan}"/>')
    elif n=='llave':
        o.append(f'<circle cx="{cx}" cy="{cy-.5*s}" r="{.3*s}" fill="none" stroke="{ink}" stroke-width="{.17*s}"/>')
        o.append(f'<rect x="{cx-.07*s}" y="{cy-.2*s}" width="{.14*s}" height="{1.0*s}" fill="{ink}"/>')
        for dy in (.5,.75): o.append(f'<rect x="{cx}" y="{cy+dy*s-.07*s}" width="{.3*s}" height="{.14*s}" fill="{ink}"/>')
    elif n=='luna':
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{.6*s}" fill="{ink}"/><circle cx="{cx+.28*s}" cy="{cy-.08*s}" r="{.5*s}" fill="{pan}"/>')
    elif n=='espada':
        poly(o,[(cx-.13*s,cy-.55*s),(cx+.13*s,cy-.55*s),(cx+.13*s,cy+.4*s),(cx,cy+.95*s),(cx-.13*s,cy+.4*s)])
        o.append(f'<rect x="{cx-.45*s}" y="{cy-.8*s}" width="{.9*s}" height="{.17*s}" fill="{ink}"/><rect x="{cx-.09*s}" y="{cy-.98*s}" width="{.18*s}" height="{.2*s}" fill="{ink}"/>')
    elif n=='estrella':
        pts=[]
        for i in range(10):
            r=.7*s if i%2==0 else .3*s; a=math.radians(i*36-90); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
        poly(o,pts)
    elif n=='montaña':
        poly(o,[(cx-.75*s,cy+.6*s),(cx-.2*s,cy-.5*s),(cx+.25*s,cy+.6*s)]); poly(o,[(cx-.05*s,cy+.6*s),(cx+.35*s,cy-.2*s),(cx+.75*s,cy+.6*s)])
    elif n=='árbol':
        o.append(f'<rect x="{cx-.07*s}" y="{cy+.35*s}" width="{.14*s}" height="{.5*s}" fill="{ink}"/>')
        poly(o,[(cx-.5*s,cy+.4*s),(cx,cy-.15*s),(cx+.5*s,cy+.4*s)]); poly(o,[(cx-.38*s,cy+.05*s),(cx,cy-.6*s),(cx+.38*s,cy+.05*s)])
    elif n=='aro':
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{.5*s}" fill="none" stroke="{ink}" stroke-width="{.2*s}"/>')
ELEM={'Drav':'espada','Kel':'estrella','osk':'torre','Khar':'luna','vel':'llave','Var':'montaña','khan':'árbol'}
def escudo_path(x,y,w,h): return f'M{x} {y}H{x+w}V{y+h*.55}Q{x+w} {y+h*.9} {x+w/2} {y+h}Q{x} {y+h*.9} {x} {y+h*.55}Z'
def escudo(o,x,y,w,h,elems,orla=0):
    o.append(f'<path d="{escudo_path(x,y,w,h)}" fill="{pan}" stroke="{ink}" stroke-width="3.4"/>')
    cid=f'c{int(x)}_{int(y)}'
    o.append(f'<clipPath id="{cid}"><path d="{escudo_path(x,y,w,h)}"/></clipPath><g clip-path="url(#{cid})">')
    n=len(elems); s=min(w/(n*1.25),h/2.1)
    for i,e in enumerate(elems):
        cx=x+w*(i+.5)/n; fig(o,ELEM[e],cx,y+h*.45,s)
        if i: o.append(f'<line x1="{x+w*i/n}" y1="{y}" x2="{x+w*i/n}" y2="{y+h}" stroke="{ink}" stroke-width="3"/>')
    o.append('</g>')
    for k in range(orla):
        g=7+k*7
        o.append(f'<path d="{escudo_path(x+g,y+g,w-2*g,h-2*g)}" fill="none" stroke="{ink}" stroke-width="{2.6 if k==0 else 1.8}"/>')
def bloque(o,x0,y0,Q,elems,orla,v):
    o.append(f'<rect x="{x0-6}" y="{y0-6}" width="{2*Q+12}" height="{2*Q+12}" rx="3" fill="{pan}" stroke="{ink}" stroke-width="2.6"/>')
    o.append(f'<path d="M{x0+Q} {y0}V{y0+2*Q}M{x0} {y0+Q}H{x0+2*Q}" stroke="{P["faint"]}" stroke-width="1.2"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{Q}" height="{Q}" fill="{P["fam"]}" opacity=".5"/>')
    escudo(o,x0+8,y0+6,Q-16,Q-10,elems,orla)
    E.sello_dado(o,x0+Q,y0+Q,v,Q/96,P)
W,H=1700,1180
o=S.svg(W,H); tx=[]; o.append('<g filter="url(#rough)">')
tx.append(f'<text x="24" y="34" fill="{P["txt"]}" font-size="20" font-family="Georgia,serif">Prototipo · nombres opacos por fusión heráldica</text>')
tx.append(f'<text x="24" y="64" fill="{P["red"]}" font-size="16" font-style="italic" font-family="Georgia,serif">Elementos onomásticos: un fragmento recurrente = una figura</text>')
for i,(k,f) in enumerate(ELEM.items()):
    x=30+i*235; y=84
    o.append(f'<rect x="{x}" y="{y}" width="215" height="190" fill="{pan}" stroke="{ink}" stroke-width="2.2"/>')
    fig(o,f,x+107,y+80,62)
    tx.append(f'<text x="{x+107}" y="{y+165}" fill="{P["txt"]}" font-size="22" text-anchor="middle" font-family="Georgia,serif">{k}</text>')
    tx.append(f'<text x="{x+107}" y="{y+184}" fill="{P["faint"]}" font-size="14" text-anchor="middle" font-family="Georgia,serif">{f}</text>')
tx.append(f'<text x="24" y="330" fill="{P["red"]}" font-size="16" font-style="italic" font-family="Georgia,serif">Nombres: partido en vertical (2 elementos); orla = casa; sello = (e₁ + 2·e₂ + 3·orla) mod 7 en lugar de NW′ (provisional)</text>')
idx={k:i+1 for i,k in enumerate(ELEM)}
nombres=[('Dravosk',['Drav','osk'],0,'Drav + osk'),('Kelvosk',['Kel','osk'],0,'Kel + osk'),('Kharvel',['Khar','vel'],1,'Khar + vel · orla simple'),('Varkhan',['Var','khan'],2,'Var + khan · orla doble')]
from kravkhel_sello import sello
Q=100
for i,(n,el,orla,gl) in enumerate(nombres):
    x0=40+i*400; y0=370
    ncode=idx[el[0]]+2*idx[el[1]]+3*orla
    v=ncode%7
    bloque(o,x0,y0,Q,el,orla,v)
    tx.append(f'<text x="{x0+Q}" y="{y0+2*Q+40}" fill="{P["txt"]}" font-size="22" text-anchor="middle" font-family="Georgia,serif">{n}</text>')
    tx.append(f'<text x="{x0+Q}" y="{y0+2*Q+62}" fill="{P["faint"]}" font-size="14" text-anchor="middle" font-family="Georgia,serif">{gl} · sello {v}</text>')
# fila 2: a tamaño de lectura (cartela con arco y banda -an) y una fusión de tres
tx.append(f'<text x="24" y="{370+2*Q+120}" fill="{P["red"]}" font-size="16" font-style="italic" font-family="Georgia,serif">Con arco de cartela, y una fusión de tres elementos (cuartelado)</text>')
y1=370+2*Q+150
for i,(n,el,orla) in enumerate([('Dravosk-an',['Drav','osk'],0),('Khar·vel·khan',['Khar','vel','khan'],1)]):
    x0=40+i*430
    bloque(o,x0,y1,Q,el,orla,(idx[el[0]]+2*idx[el[1]]+(3*idx[el[2]] if len(el)>2 else 0)+3*orla)%7)
    o.append(f'<path d="M{x0+4} {y1-16} Q{x0+Q} {y1-46} {x0+2*Q-4} {y1-16}" fill="none" stroke="{P["red"]}" stroke-width="4"/>')
    if n=='Dravosk-an':
        bw=30*Q/96
        for k,t in enumerate([4,0,4]):
            cxx=x0+Q-1.5*bw+k*bw+bw/2; o.append(f'<rect x="{cxx-bw/2}" y="{y1+2*Q+12}" width="{bw}" height="{bw}" fill="{pan}" stroke="{ink}" stroke-width="1.6"/>'); E.forma(o,t,cxx,y1+2*Q+12+bw/2,bw*.34,P) if t else None
    tx.append(f'<text x="{x0+Q}" y="{y1+2*Q+66}" fill="{P["txt"]}" font-size="20" text-anchor="middle" font-family="Georgia,serif">{n}</text>')
o.append('</g>'); o+=tx; o.append('</svg>')
open(str(R.LAMINAS / 'heraldica.svg'),'w').write('\n'.join(o)); S.png(str(R.LAMINAS / 'heraldica.svg'),str(R.LAMINAS / 'prototipo_heraldica.png'))
