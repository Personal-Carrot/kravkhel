import sys
import kravkhel_rutas as R
import kravkhel_estampa as S
P=S.P; Q=56; BW=2*Q+30; POR=8; RH=2*Q+80
reg=[l.split(None,2) for l in open(str(R.GLIFOS / 'nombres_registro.txt')) if l.strip() and not l.startswith('#')]
reg=[(r[0],r[1],r[2].strip() if len(r)>2 else '') for r in reg]
W=60+POR*BW; H=110+((len(reg)+POR-1)//POR)*RH
o=S.svg(W,H); tx=[f'<text x="30" y="40" fill="{P["txt"]}" font-size="24" font-family="Georgia,serif">Registro de nombres asignados (familia 05): {len(reg)} nombres, lleno</text>']
o.append('<g filter="url(#rough)">')
for i,(n,c,t) in enumerate(reg):
    x=30+(i%POR)*BW; y=90+(i//POR)*RH
    S.E.bloque(o,x,y,dict(w=n,c=c),Q,P)
    xa,xb=x+4,x+2*Q-4; o.append(f'<path d="M{xa} {y-14} Q{(xa+xb)/2} {y-32} {xb} {y-14}" fill="none" stroke="{P["red"]}" stroke-width="3"/>')
    tx.append(f'<text x="{x+Q}" y="{y+2*Q+30}" fill="{P["txt"]}" font-size="16" text-anchor="middle" font-family="Georgia,serif">{n}</text>')
    tx.append(f'<text x="{x+Q}" y="{y+2*Q+50}" fill="{P["red"]}" font-size="12" text-anchor="middle" font-family="Georgia,serif">{c}</text>')
o.append('</g>'); o+=tx; o.append('</svg>'); open(str(R.LAMINAS / 'atlas_nombres.svg'),'w').write('\n'.join(o))
S.png(str(R.LAMINAS / 'atlas_nombres.svg'),str(R.LAMINAS / 'atlas_nombres.png'))
