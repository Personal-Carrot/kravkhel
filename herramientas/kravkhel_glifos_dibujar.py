#!/usr/bin/env python3
"""Dibuja una placa SVG de logogramas NW (§9) a partir de una tabla.
Formato (una por línea): raiz codigo grupo|glosa   ('#' comentario)
    python3 kravkhel_glifos_dibujar.py tabla.txt salida.svg [NE SW SE]  -> con tres números opcionales
Cada celda muestra la marca de familia (púrpura), el diferenciador, el código y NW′ mod 7.
Función glifo_svg(codigo) y sello(codigo, ne=0, se=0, sw=0) reutilizables."""
import sys,math
ink='#e8e0d0'; dim='#8a8378'; pur='#8b6aae'; bg='#1b1a19'
def sello(c,ne=0,se=0,sw=0): return (sum((i+1)*int(x) for i,x in enumerate(c))+2*ne+3*se+4*sw)%7
def trazo(o,t,cx,cy,r=12):
    L=lambda x1,y1,x2,y2,w=5:o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ink}" stroke-width="{w}"/>')
    if t==1:L(cx-r,cy,cx+r,cy)
    elif t==2:L(cx,cy-r,cx,cy+r)
    elif t==3:L(cx-r+2,cy+r,cx+r-2,cy-r)
    elif t==4:L(cx-r+2,cy-r,cx+r-2,cy+r)
    elif t==5:o.append(f'<polyline points="{cx-r},{cy+r-3} {cx-2},{cy-r+2} {cx+1},{cy+2} {cx+r},{cy-r+3}" fill="none" stroke="{ink}" stroke-width="4.5"/>')
def glifo_svg(o,c,gx,gy,s=36):
    for k in range(6):
        cx=gx+(k%2)*(s+6)+s/2; cy=gy+(k//2)*(s+6)+s/2
        o.append(f'<rect x="{cx-s/2}" y="{cy-s/2}" width="{s}" height="{s}" fill="none" stroke="{pur if k<2 else "#2c2a27"}" stroke-width="{2 if k<2 else 1.5}"/>')
        if int(c[k]): trazo(o,int(c[k]),cx,cy)
def placa(filas,titulo,PER=6,CW=150,CH=200):
    G={}
    for r,c,g in filas:
        grp,_,gl=g.partition('|'); G.setdefault(grp,[]).append((r,c,gl))
    rows=sum((len(v)+PER-1)//PER for v in G.values())
    H=40+rows*CH+len(G)*30+20; W=40+PER*CW+20
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif"><rect width="100%" height="100%" fill="{bg}"/>']
    T=lambda x,y,t,s=12,c=dim,a='middle':o.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{s}" text-anchor="{a}">{t}</text>')
    T(20,26,titulo,14,ink,'start'); y=40
    for name,items in G.items():
        T(20,y+16,name,14,ink,'start'); y+=26
        for i,(r,c,gl) in enumerate(items):
            x=20+(i%PER)*CW; yy=y+(i//PER)*CH
            o.append(f'<rect x="{x}" y="{yy}" width="{CW-10}" height="{CH-10}" rx="8" fill="none" stroke="#3a3733" stroke-width="2"/>')
            glifo_svg(o,c,x+(CW-10)/2-39,yy+10)
            T(x+(CW-10)/2,yy+154,r,14,ink); T(x+(CW-10)/2,yy+170,gl,11); T(x+(CW-10)/2,yy+186,f'{c} · NW′ {sello(c)}',11,pur)
        y+=((len(items)+PER-1)//PER)*CH+4
    o.append('</svg>'); return '\n'.join(o),W,H
if __name__=='__main__':
    if len(sys.argv)<3: sys.exit(__doc__)
    filas=[]
    for l in open(sys.argv[1],encoding='utf-8'):
        l=l.split('#')[0].strip()
        if l: p=l.split(None,2); filas.append((p[0],p[1],p[2] if len(p)>2 else 'Glifos|'))
    svg,W,H=placa(filas,'Logogramas NW · marca de familia en púrpura, diferenciador debajo')
    open(sys.argv[2],'w',encoding='utf-8').write(svg); print(W,H)
