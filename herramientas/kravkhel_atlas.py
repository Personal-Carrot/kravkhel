#!/usr/bin/env python3
"""Atlas en piel estampa: placas de logogramas por lote, bloques numéricos y banda de derivación."""
import kravkhel_rutas as R
import sys
from pathlib import Path
import kravkhel_estilo2 as E, kravkhel_estampa as S, kravkhel_bloques as K
P=S.P
def leer(fn):
    out=[]
    for l in open(fn,encoding='utf-8'):
        l=l.split('#')[0].strip()
        if not l: continue
        p=l.split(None,2); out.append((p[0],p[1],p[2] if len(p)>2 else ''))
    return out
def glifo(o,c,x,y,w=56,h=48):
    for i in range(6):
        cx=x+(i%2)*w+w/2; cy=y+(i//2)*h+h/2
        o.append(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" fill="{P["fam"] if i<2 else "none"}" stroke="{P["fam_line"] if i<2 else P["faint"]}" stroke-width="1.6"/>')
        if int(c[i]): E.trazo(o,int(c[i]),cx,cy,min(w*.45,h*.5),11,P)
def nwp(c): return sum((i+1)*int(x) for i,x in enumerate(c))
def placa(filas,titulo,salida,PER=6,CW=215,CH=265):
    G={}
    for r,c,g in filas:
        grp,_,gl=g.partition('|'); G.setdefault(grp or 'Glifos',[]).append((r,c,gl))
    rows=sum((len(v)+PER-1)//PER for v in G.values()); W=40+PER*CW; H=70+rows*CH+len(G)*36
    o=S.svg(W,H); tx=[f'<text x="20" y="30" fill="{P["txt"]}" font-size="17" font-family="Georgia,serif">{titulo}</text>']
    o.append('<g filter="url(#rough)">'); y=60
    for name,items in G.items():
        tx.append(f'<text x="20" y="{y+16}" fill="{P["red"]}" font-size="15" font-style="italic" font-family="Georgia,serif">{name}</text>'); y+=30
        for i,(r,c,gl) in enumerate(items):
            x=20+(i%PER)*CW; yy=y+(i//PER)*CH
            o.append(f'<rect x="{x}" y="{yy}" width="{CW-14}" height="{CH-14}" fill="{P["panel"]}" stroke="{P["ink"]}" stroke-width="2.2"/>')
            glifo(o,c,x+(CW-14)/2-56,yy+14)
            tx.append(f'<text x="{x+(CW-14)/2}" y="{yy+188}" fill="{P["txt"]}" font-size="20" text-anchor="middle" font-family="Georgia,serif">{r}</text>')
            tx.append(f'<text x="{x+(CW-14)/2}" y="{yy+208}" fill="{P["faint"]}" font-size="13" text-anchor="middle" font-family="Georgia,serif">{gl[:26]}</text>')
            tx.append(f'<text x="{x+(CW-14)/2}" y="{yy+226}" fill="{P["red"]}" font-size="13" text-anchor="middle" font-family="Georgia,serif">{c} · NW′ {nwp(c)} (mod 7 = {nwp(c)%7})</text>')
        y+=((len(items)+PER-1)//PER)*CH+6
    o.append('</g>'); o+=tx; o.append('</svg>'); open(salida,'w').write('\n'.join(o)); S.png(salida,salida.replace('.svg','.png'))
def placa_si(fn, titulo, salida, **kw):
    if not Path(fn).exists():
        print(f'Se omite {Path(fn).name}: no está incluido en el paquete')
        return
    placa(leer(fn), titulo, salida, **kw)
placa_si(str(R.GLIFOS / 'glifos_piloto.txt'),'Logogramas · piloto (37)',str(R.LAMINAS / 'atlas_piloto.svg'))
for n in (1,2,3): placa_si(str(R.GLIFOS / f'glifos_lote{n}.txt'),f'Logogramas · lote {n}',str(R.LAMINAS / f'atlas_lote{n}.svg'))
placa([('vrek','110001','Raíces nuevas|contar, medir'),('nathrek','340040','Raíces nuevas|auditoría')],'Logogramas · añadidos en v3.57',str(R.LAMINAS / 'atlas_nuevos.svg'),PER=7)
# numéricos
tab={'unidad':'201111','vrek':'202222','a-skolv':'203333','e-thurk':'204444','u-dralesk':'205555'}
Q=90; BW=2*Q+26; W=40+4*BW; H=80+5*(2*Q+80)
o=S.svg(W,H); tx=[f'<text x="20" y="30" fill="{P["txt"]}" font-size="17" font-family="Georgia,serif">Bloques numéricos · magnitud (NW) × multiplicador 1–4 (SW)</text>']
o.append('<g filter="url(#rough)">')
for r,(n,c) in enumerate(tab.items()):
    for m in range(1,5):
        b=dict(w=f'{n} ×{m}',c=c,num=True,sw=m); x0=30+(m-1)*BW; y0=70+r*(2*Q+80)
        s=E.bloque(o,x0,y0,b,Q,P); tx.append(f'<text x="{x0+Q}" y="{y0+2*Q+34}" fill="{P["txt"]}" font-size="13" text-anchor="middle" font-family="Georgia,serif">{b["w"]} · sello {s}</text>')
o.append('</g>'); o+=tx; o.append('</svg>'); open(str(R.LAMINAS / 'atlas_numeros.svg'),'w').write('\n'.join(o)); S.png(str(R.LAMINAS / 'atlas_numeros.svg'),str(R.LAMINAS / 'atlas_numeros.png'))
# banda
marks=[l.split('#')[0].split() for l in open(str(R.GLIFOS / 'banda_derivacion.txt')) if l.split('#')[0].strip() and len(l.split('#')[0].split())==3]
W=40+4*260; rows=(len(marks)+3)//4; H=80+rows*110
o=S.svg(W,H); tx=[f'<text x="20" y="30" fill="{P["txt"]}" font-size="17" font-family="Georgia,serif">Banda de derivación · 24 marcas (tres celdas, b₃ = (b₁+b₂) mod 5)</text>']
o.append('<g filter="url(#rough)">')
for i,(s_,c,b) in enumerate(marks):
    x=20+(i%4)*260; y=56+(i//4)*110; bw=40
    o.append(f'<rect x="{x}" y="{y}" width="246" height="98" fill="{P["panel"]}" stroke="{P["ink"]}" stroke-width="2"/>')
    for k,t in enumerate([int(ch) for ch in c]):
        cx=x+16+k*bw+bw/2; o.append(f'<rect x="{cx-bw/2}" y="{y+30}" width="{bw}" height="{bw}" fill="none" stroke="{P["ink"]}" stroke-width="1.8"/>'); E.forma(o,t,cx,y+30+bw/2,bw*.34,P)
    tx.append(f'<text x="{x+16}" y="{y+18}" fill="{P["txt"]}" font-size="15" font-family="Georgia,serif">-{s_}</text>')
    tx.append(f'<text x="{x+150}" y="{y+58}" fill="{P["red"]}" font-size="13" font-family="Georgia,serif">{c} · β {b}</text>')
o.append('</g>'); o+=tx; o.append('</svg>'); open(str(R.LAMINAS / 'atlas_banda.svg'),'w').write('\n'.join(o)); S.png(str(R.LAMINAS / 'atlas_banda.svg'),str(R.LAMINAS / 'atlas_banda.png'))
