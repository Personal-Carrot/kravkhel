import sys
import kravkhel_rutas as R
from kravkhel_textos import T
from kravkhel_escribano import escribe
import kravkhel_estampa as S, kravkhel_bloques as K
def rotulo(b):
    w=b['w']
    if b.get('band') and not w.startswith('-'): w+='+'+b['band']
    elif b.get('band') and w.startswith('-') and b['c']=='000000': pass
    if b.get('ne'): w+={1:'·rha',2:'·tha',3:'·nna'}[b['ne']]
    if b.get('m'): w+='·'+{1:'eth',2:'oth',3:'ith',4:'ash'}[b['m']]
    if b.get('se'): w+='·'+('s' if b['se']==1 else 'r')
    if b.get('sw')==4 and not b.get('num'): w+='+ath'
    return w
todas=[]
for n,(t,ls) in enumerate(T.items(),2):
    par=[]
    for l in ls:
        b,lag=escribe(l)
        for x in b: x['w']=rotulo(x)
        par.append(dict(t=l,bloques=b)); todas+=lag
    tab=S.render(par,str(R.LAMINAS / f'texto{n}.svg'),Q=90,POR=8,titulo=t)
    S.png(str(R.LAMINAS / f'texto{n}.svg'),str(R.LAMINAS / f'texto{n}.png'))
    with open(str(R.LAMINAS / f'texto{n}_bloques.txt'),'w') as f:
        for p in par:
            f.write(p['t']+'\n')
            for b in p['bloques']: f.write(f"  {b['w']:20s} {b['c']} sello={b['sello']}\n")
print(sorted(set(todas)))
