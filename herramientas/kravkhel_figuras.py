#!/usr/bin/env python3
"""Vocabulario de figuras heráldicas: siluetas macizas + regla de distancia (atributos: aspecto, hueco, masas, contorno, simetría)."""
import kravkhel_rutas as RUTAS
import sys,math,itertools

import kravkhel_estampa as S
P=S.P; ink=P['ink']; pan=P['panel']
def pl(o,pts,fill=ink): o.append('<polygon points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+f'" fill="{fill}"/>')
def R(o,x,y,w,h,fill=ink,rx=0): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>')
def C(o,x,y,r,fill=ink,stroke=None,sw=0):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill if stroke is None else "none"}"'+(f' stroke="{stroke}" stroke-width="{sw}"' if stroke else '')+'/>')
def Pa(o,d,fill=ink,stroke=None,sw=0,cap='butt'):
    o.append(f'<path d="{d}" fill="{fill if stroke is None else "none"}"'+(f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round"' if stroke else '')+'/>')
def f_sello(o): C(o,0,0,.88); C(o,0,0,.62,stroke=pan,sw=.1); pl(o,[(0,-.9),(-.14,-.7),(.14,-.7)],pan); R(o,-.17,-.17,.34,.34,pan)
def f_balanza(o):
    R(o,-.06,-.8,.12,1.5); R(o,-.9,-.78,1.8,.11); R(o,-.38,.68,.76,.1)
    for sx in (-1,1):
        Pa(o,f'M{.72*sx} {-.7} L{.45*sx} {.05} M{.72*sx} {-.7} L{.99*sx} {.05}',stroke=ink,sw=.05)
        Pa(o,f'M{.45*sx} .05 H{.99*sx} A.27 .27 0 0 {1 if sx>0 else 0} {.45*sx} .05 Z')
def f_pluma(o):
    o.append(f'<g transform="rotate(30)"><ellipse cx="0" cy="-.1" rx=".26" ry=".8" fill="{ink}"/><line x1="0" y1="-.85" x2="0" y2=".85" stroke="{pan}" stroke-width=".05"/></g>'); pl(o,[(-.42,.62),(-.58,.9),(-.2,.76)])
def f_pergamino(o):
    R(o,-.6,-.42,1.2,.84)
    for sx in (-1,1): C(o,.6*sx,0,.45); C(o,.6*sx,0,.22,stroke=pan,sw=.07)
    for y in (-.2,0,.2): R(o,-.4,y-.025,.8,.05,pan)
def f_llave(o):
    C(o,0,-.5,.3,stroke=ink,sw=.17); R(o,-.07,-.2,.14,1.0)
    for dy in (.5,.75): R(o,0,dy-.07,.3,.14)
def f_libro(o):
    pl(o,[(-.95,-.5),(-.03,-.38),(-.03,.62),(-.95,.5)]); pl(o,[(.95,-.5),(.03,-.38),(.03,.62),(.95,.5)])
    for y in (-.1,.1,.3): Pa(o,f'M-.8 {y} L-.2 {y+.06} M.8 {y} L.2 {y+.06}',stroke=pan,sw=.05)
def f_puerta(o):
    R(o,-.5,-.2,1,1.0); Pa(o,'M-.5 -.2 A.5 .5 0 0 1 .5 -.2 Z'); Pa(o,'M-.24 .8 V0 A.24 .24 0 0 1 .24 0 V.8 Z',pan)
def f_puente(o):
    R(o,-.95,-.25,1.9,.3); R(o,-.95,.05,1.9,.6); Pa(o,'M-.5 .65 V.35 A.5 .4 0 0 1 .5 .35 V.65 Z',pan)
    for sx in (-1,1): R(o,.8*sx-.07,-.5,.14,.3)
def f_torre(o):
    R(o,-.5,-.25,1,.95)
    for i in range(3): R(o,-.5+i*.4,-.55,.2,.35)
    Pa(o,'M-.16 .7 V.25 A.16 .16 0 0 1 .16 .25 V.7 Z',pan)
def f_muralla(o):
    R(o,-.95,-.1,1.9,.7)
    for i in range(4): R(o,-.95+i*.55,-.4,.3,.35)
def f_anillos(o):
    for r in (.25,.57,.88): C(o,0,0,r,stroke=ink,sw=.13)
def f_cuervo(o):
    o.append(f'<ellipse cx="-.1" cy=".12" rx=".55" ry=".3" fill="{ink}" transform="rotate(-15)"/>'); C(o,.42,-.22,.22)
    pl(o,[(.6,-.28),(.97,-.16),(.6,-.1)]); pl(o,[(-.5,.15),(-.97,.38),(-.88,.08)]); Pa(o,'M-.05 .4 V.8 M.12 .4 V.8',stroke=ink,sw=.07)
def f_lobo(o):
    pl(o,[(-.72,-.78),(-.36,-.3),(.36,-.3),(.72,-.78),(.78,.1),(.26,.78),(0,.92),(-.26,.78),(-.78,.1)]); pl(o,[(-.42,-.02),(-.12,.06),(-.28,.2)],pan); pl(o,[(.42,-.02),(.12,.06),(.28,.2)],pan)
def f_ciervo(o):
    pl(o,[(-.3,.1),(.3,.1),(.2,.82),(0,.95),(-.2,.82)])
    for s in (-1,1): Pa(o,f'M{.2*s} .1 L{.5*s} -.3 L{.45*s} -.85 M{.5*s} -.3 L{.85*s} -.45 M{.42*s} -.55 L{.72*s} -.78',stroke=ink,sw=.1)
def f_montana(o): pl(o,[(-.8,.6),(-.2,-.5),(.25,.6)]); pl(o,[(-.05,.6),(.35,-.2),(.8,.6)])
def f_luna(o): C(o,0,0,.65); C(o,.3,-.08,.54,pan)
def f_estrella(o):
    pl(o,[((.75 if i%2==0 else .32)*math.cos(math.radians(i*36-90)),(.75 if i%2==0 else .32)*math.sin(math.radians(i*36-90))) for i in range(10)])
def f_arbol(o): R(o,-.07,.4,.14,.5); pl(o,[(-.5,.45),(0,-.1),(.5,.45)]); pl(o,[(-.38,.1),(0,-.55),(.38,.1)])
def f_llama(o):
    Pa(o,'M0 -.95 C.3 -.5 .72 -.2 .62 .35 C.52 .8 .1 .92 0 .92 C-.1 .92 -.52 .8 -.62 .35 C-.72 -.2 -.3 -.5 0 -.95 Z'); Pa(o,'M0 -.1 C.15 .15 .3 .3 .24 .55 C.18 .75 .05 .8 0 .8 C-.05 .8 -.18 .75 -.24 .55 C-.3 .3 -.15 .15 0 -.1 Z',pan)
def f_espada(o): pl(o,[(-.13,-.55),(.13,-.55),(.13,.4),(0,.95),(-.13,.4)]); R(o,-.45,-.8,.9,.17); R(o,-.09,-.98,.18,.2)
def f_yelmo(o):
    Pa(o,'M-.7 .7 V0 A.7 .7 0 0 1 .7 0 V.7 Z'); R(o,-.45,.02,.9,.13,pan)
    for x in (-.4,-.2,0,.2,.4): R(o,x-.025,.3,.05,.3,pan)
def f_yunque(o): pl(o,[(-.8,-.4),(.6,-.4),(.95,-.2),(.6,-.1),(.35,-.1),(.35,.3),(.6,.6),(-.6,.6),(-.35,.3),(-.35,-.1),(-.8,-.1)])
def f_lanza(o): R(o,-.05,-.4,.1,1.4); pl(o,[(0,-.98),(.2,-.45),(-.2,-.45)])
def f_campana(o): Pa(o,'M-.4 -.5 C-.4 -.92 .4 -.92 .4 -.5 C.4 0 .6 .4 .75 .55 L-.75 .55 C-.6 .4 -.4 0 -.4 -.5 Z'); C(o,0,.72,.13)
# atributos: aspecto(a=alta,w=ancha,c=compacta) hueco(0/1) masas(1/2) contorno(l=liso,d=dentado) simetría(s/a)
F={
'sello del Archivo':(f_sello,'c',1,1,'l','s'),'balanza':(f_balanza,'w',1,2,'l','s'),'pluma':(f_pluma,'a',0,1,'l','a'),'pergamino':(f_pergamino,'w',0,2,'l','s'),
'llave':(f_llave,'a',1,1,'d','a'),'libro':(f_libro,'w',0,2,'l','s'),'puerta':(f_puerta,'a',1,1,'l','s'),'puente':(f_puente,'w',1,1,'l','s'),
'torre':(f_torre,'a',1,1,'d','s'),'muralla':(f_muralla,'w',0,1,'d','s'),'anillos':(f_anillos,'c',1,2,'l','s'),'cuervo':(f_cuervo,'c',0,1,'l','a'),
'lobo':(f_lobo,'c',0,1,'d','s'),'ciervo':(f_ciervo,'a',0,2,'d','s'),'montaña':(f_montana,'w',0,2,'d','a'),'luna':(f_luna,'c',0,1,'l','a'),
'estrella':(f_estrella,'c',0,1,'d','s'),'árbol':(f_arbol,'a',0,2,'d','s'),'llama':(f_llama,'a',1,1,'d','a'),'espada':(f_espada,'a',0,2,'l','s'),
'yelmo':(f_yelmo,'c',1,1,'l','s'),'yunque':(f_yunque,'w',0,1,'l','a'),'lanza':(f_lanza,'a',0,2,'d','s'),'campana':(f_campana,'c',1,1,'l','s')}
def dist(a,b): return sum(x!=y for x,y in zip(F[a][1:],F[b][1:]))
def conflictos(min_d=2):
    import json; v=json.load(open('/tmp/iou.json')); return [(k.split('|')[0],k.split('|')[1],round(x,2)) for k,x in v.items() if x>0.55]
def dibuja(o,n,cx,cy,s):
    o.append(f'<g transform="translate({cx},{cy}) scale({s})">'); F[n][0](o); o.append('</g>')
if __name__=='__main__':
    cf=conflictos(); print(len(F),'figuras;',len(cf),'pares con IoU > 0.55'); 
    for a,b,d in cf: print(f'  {a} / {b}  IoU={d}')
    # subconjunto máximo (greedy por orden) con distancia >=2
    W,H=1640,1290; o=S.svg(W,H); tx=[]; o.append('<g filter="url(#rough)">')
    tx.append(f'<text x="24" y="34" fill="{P["txt"]}" font-size="20" font-family="Georgia,serif">Candidatas de figura heráldica · en rojo, las que chocan por silueta (solapamiento > 55 %)</text>')
    marc=set(); 
    for a,b,d in cf: marc|={a,b}
    for i,n in enumerate(F):
        x=24+(i%6)*268; y=60+(i//6)*300
        o.append(f'<rect x="{x}" y="{y}" width="250" height="278" fill="{pan}" stroke="{P["red"] if n in marc else ink}" stroke-width="{3.2 if n in marc else 2}"/>')
        dibuja(o,n,x+125,y+105,78)
        tx.append(f'<text x="{x+125}" y="{y+222}" fill="{P["txt"]}" font-size="21" text-anchor="middle" font-family="Georgia,serif">{n}</text>')
        cs=[f'{b if a==n else a} {d}' for a,b,d in cf if n in (a,b)]
        if cs: tx.append(f'<text x="{x+125}" y="{y+246}" fill="{P["red"]}" font-size="13" text-anchor="middle" font-family="Georgia,serif">{" · ".join(cs)[:40]}</text>')
    o.append('</g>'); o+=tx; o.append('</svg>'); open(str(RUTAS.LAMINAS / 'figuras.svg'),'w').write('\n'.join(o)); S.png(str(RUTAS.LAMINAS / 'figuras.svg'),str(RUTAS.LAMINAS / 'figuras_candidatas.png'))
