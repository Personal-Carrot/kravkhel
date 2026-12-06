import sys
import kravkhel_rutas as R
import kravkhel_puntua as U, kravkhel_estampa as S
from kravkhel_textos import T
from punt_demo_rotulo import rotulo
for n,(t,ls) in enumerate(T.items(),2):
    par=[]
    for i,l in enumerate(ls):
        b,lag=U.escribe_p(l,doc=(i==len(ls)-1))
        for x in b:
            if not x.get('punt'): x['w']=rotulo(x)
        par.append(dict(t=l,bloques=b))
    U.render(par,str(R.LAMINAS / f'texto{n}.svg'),Q=90,POR=8,titulo=t+' · con puntuación')
    S.png(str(R.LAMINAS / f'texto{n}.svg'),str(R.LAMINAS / f'texto{n}.png'))
    from kravkhel_estilo2 import bloque
    print(n,sum(1 for p in par for b in p['bloques'] if b.get('punt')),'marcas',sum(1 for p in par for b in p['bloques'] if not b.get('punt')),'bloques')
