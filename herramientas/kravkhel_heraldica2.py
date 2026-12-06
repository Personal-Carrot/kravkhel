#!/usr/bin/env python3
"""Prototipo 2: figura silueta sobre disco (campo circular), acompañante 'sobre/bajo/en abismo'. Prueba de fusión a distancia."""
import kravkhel_rutas as R
import sys,math

import kravkhel_estampa as S, kravkhel_estilo2 as E, kravkhel_heraldica as H0
P=S.P; ink=P['ink']; pan=P['panel']; luz='#f3e8cc'
def poly(o,pts,fill=ink): o.append('<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="{fill}"/>')
def cuervo(o,cx,cy,s):
    o.append(f'<ellipse cx="{cx}" cy="{cy+.02*s}" rx="{.33*s}" ry="{.78*s}" fill="{ink}"/>')
    o.append(f'<circle cx="{cx+.02*s}" cy="{cy-.8*s}" r="{.25*s}" fill="{ink}"/>')
    poly(o,[(cx+.18*s,cy-.92*s),(cx+.72*s,cy-.72*s),(cx+.2*s,cy-.6*s)])
    poly(o,[(cx-.2*s,cy+.6*s),(cx+.2*s,cy+.6*s),(cx+.11*s,cy+1.3*s),(cx-.11*s,cy+1.3*s)])
    o.append(f'<circle cx="{cx+.1*s}" cy="{cy-.84*s}" r="{.045*s}" fill="{luz}"/>')
    o.append(f'<path d="M{cx-.12*s} {cy-.3*s}Q{cx-.2*s} {cy+.3*s} {cx-.06*s} {cy+.9*s}" fill="none" stroke="{luz}" stroke-width="{.035*s}"/>')
def ola(o,cx,cy,s):
    for k in range(3):
        y=cy+(k-1)*.34*s
        o.append(f'<path d="M{cx-.8*s} {y}q{.2*s} {-.35*s} {.4*s} 0t{.4*s} 0t{.4*s} 0t{.4*s} 0" fill="none" stroke="{ink}" stroke-width="{.14*s}" stroke-linecap="round"/>')
def puente(o,cx,cy,s):
    o.append(f'<rect x="{cx-.9*s}" y="{cy-.15*s}" width="{1.8*s}" height="{.2*s}" fill="{ink}"/>')
    for dx in (-.5,.5): o.append(f'<path d="M{cx+dx*s-.35*s} {cy+.05*s}v{.55*s}h{.7*s}v{-.55*s}a{.35*s} {.4*s} 0 0 0 {-.7*s} 0Z" fill="{ink}"/>')
def fig(o,n,cx,cy,s):
    if n=='cuervo': cuervo(o,cx,cy,s)
    elif n=='ola': ola(o,cx,cy,s)
    elif n=='puente': puente(o,cx,cy,s)
    else:
        # reutiliza torre/llave/montaña de la versión 1 con el fondo claro
        H0.pan=luz; H0.fig(o,n,cx,cy,s)
def disco(o,t,cx,cy,r):
    if t=='llena':
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{luz}" stroke="{ink}" stroke-width="{r*.07}"/>')
        for k in range(1,9): o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*(1-k*.105)}" fill="none" stroke="{ink}" stroke-width="{r*.03}"/>')
    elif t=='anillo': o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{luz}" stroke="{ink}" stroke-width="{r*.07}"/><circle cx="{cx}" cy="{cy}" r="{r*.8}" fill="none" stroke="{ink}" stroke-width="{r*.14}"/>')
    elif t=='sol':
        for i in range(12):
            a=math.radians(i*30); b=math.radians(i*30+15)
            poly(o,[(cx+r*math.cos(a-.12),cy+r*math.sin(a-.12)),(cx+r*1.18*math.cos(b),cy+r*1.18*math.sin(b)),(cx+r*math.cos(a+.12+.13),cy+r*math.sin(a+.12+.13))])
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{luz}" stroke="{ink}" stroke-width="{r*.07}"/>')
def emblema(o,cx,cy,R,principal,disc,acomp=None,pos='bajo'):
    disco(o,disc,cx,cy,R)
    s=R*.62
    o.append('<g filter="url(#halo)">'); fig(o,principal,cx,cy-(R*.08 if principal=='cuervo' else 0),s*(1.0 if principal!='cuervo' else .8)); o.append('</g>')
    if acomp:
        ax,ay={'bajo':(cx,cy+R*.62),'sobre':(cx+R*.5,cy-R*.52),'abismo':(cx,cy)}[pos]
        sz=s*(.42 if pos!='abismo' else .3)
        o.append(f'<circle cx="{ax}" cy="{ay}" r="{sz*.95}" fill="{luz}" stroke="{ink}" stroke-width="2.4"/>') if pos!='abismo' else None
        fig(o,acomp,ax,ay,sz)
NOM=[('Reino (reservado)','cuervo','llena',None,None,'cuervo + luna'),('Dravosk','torre','anillo',None,None,'torre + anillo'),('Kharvel','llave','llena','ola','bajo','llave + luna · ola bajo'),('Varkhan','montaña','sol','cuervo','sobre','montaña + sol · cuervo sobre')]
W,H=1700,1060; o=S.svg(W,H); o.insert(1,f'<defs><filter id="halo" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="3.2" result="d"/><feFlood flood-color="{luz}"/><feComposite in2="d" operator="in" result="h"/><feMerge><feMergeNode in="h"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'); tx=[]; o.append('<g filter="url(#rough)">')
tx.append(f'<text x="24" y="34" fill="{P["txt"]}" font-size="20" font-family="Georgia,serif">Prototipo 2 · figura sobre disco (campo circular), acompañante sobre / bajo / en abismo</text>')
tx.append(f'<text x="24" y="62" fill="{P["red"]}" font-size="16" font-style="italic" font-family="Georgia,serif">Tamaño grande</text>')
for i,(n,p,d,a,pos,gl) in enumerate(NOM):
    cx=215+i*410; cy=225
    emblema(o,cx,cy,130,p,d,a,pos)
    tx.append(f'<text x="{cx}" y="{cy+168}" fill="{P["txt"]}" font-size="22" text-anchor="middle" font-family="Georgia,serif">{n}</text><text x="{cx}" y="{cy+190}" fill="{P["faint"]}" font-size="14" text-anchor="middle" font-family="Georgia,serif">{gl}</text>')
tx.append(f'<text x="24" y="470" fill="{P["red"]}" font-size="16" font-style="italic" font-family="Georgia,serif">En el cuadrante NW de un bloque (B = 200 px, el mínimo de lectura)</text>')
Q=100
for i,(n,p,d,a,pos,gl) in enumerate(NOM):
    x0=40+i*410; y0=500
    o.append(f'<rect x="{x0-6}" y="{y0-6}" width="{2*Q+12}" height="{2*Q+12}" rx="3" fill="{pan}" stroke="{ink}" stroke-width="2.6"/><path d="M{x0+Q} {y0}V{y0+2*Q}M{x0} {y0+Q}H{x0+2*Q}" stroke="{P["faint"]}" stroke-width="1.2"/>')
    emblema(o,x0+Q/2,y0+Q/2,Q/2-6,p,d,a,pos)
    E.sello_dado(o,x0+Q,y0+Q,[0,3,5,1][i],Q/96,P)
tx.append(f'<text x="24" y="{500+2*Q+50}" fill="{P["red"]}" font-size="16" font-style="italic" font-family="Georgia,serif">Prueba de fusión a distancia (escala 18 %): ¿se leen como una sola forma?</text>')
for i,(n,p,d,a,pos,gl) in enumerate(NOM):
    o.append(f'<g transform="translate({90+i*300},{500+2*Q+150}) scale(.38)">'); emblema(o,0,0,130,p,d,a,pos); o.append('</g>')
    o.append(f'<g transform="translate({90+i*300+150},{500+2*Q+150}) scale(.18)">'); emblema(o,0,0,130,p,d,a,pos); o.append('</g>')
o.append('</g>'); o+=tx; o.append('</svg>')
open(str(R.LAMINAS / 'heraldica2.svg'),'w').write('\n'.join(o)); S.png(str(R.LAMINAS / 'heraldica2.svg'),str(R.LAMINAS / 'prototipo_heraldica2.png'))
