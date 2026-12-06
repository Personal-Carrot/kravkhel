#!/usr/bin/env python3
"""Asigna códigos de la familia 05 a nombres nuevos o a los que incumplen la paridad (v3.92).
Misma regla que kravkhel_nombres.py: 05 r3 r4 r5 r6, r6=(r3+r4+r5) mod 6; distancia efectiva >=2 entre nombres y contra todas las raíces."""
import kravkhel_rutas as R
import sys,hashlib,itertools

import kravkhel_glifos_validar as V
TAB={}
for l in open(str(R.GLIFOS / 'glifos_todos.txt')):
    p=l.split()
    if len(p)>=2 and len(p[1])==6 and p[1].isdigit() and not p[0].startswith('#'): TAB[p[0]]=p[1]
RAICES=[c for n,c in TAB.items() if not c.startswith('05')]
lines=[l.rstrip('\n') for l in open(str(R.GLIFOS / 'nombres_registro.txt'))]
head=lines[0]; reg={}; tipo={}
for l in lines[1:]:
    if not l.strip(): continue
    p=l.split(None,2); reg[p[0]]=p[1]; tipo[p[0]]=p[2] if len(p)>2 else ''
reasignar=sys.argv[1].split(',')
nuevos=[a.split(':') for a in sys.argv[2].split(',')] if len(sys.argv)>2 else []
for n in reasignar: reg.pop(n,None)
lista=[(n,tipo.get(n,'')) for n in reasignar]+nuevos
base=dict(reg)
cand=[]
for x in range(216):
    r3,r4,r5=x//36,(x//6)%6,x%6; c=f'05{r3}{r4}{r5}{(r3+r4+r5)%6}'
    if sum(d!='0' for d in c[2:])<3: continue
    if all(V.efectiva(c,r)>=2 for r in RAICES) and all(V.efectiva(c,o)>=2 for o in base.values()): cand.append(c)
sys.setrecursionlimit(10000)
sol={}
def dfs(i):
    if i==len(lista): return True
    n,t=lista[i]; h=int(hashlib.md5(n.encode()).hexdigest(),16)
    orden=sorted(cand,key=lambda c:(int(c[2:],6)*7+h)%997)
    for c in orden:
        if all(V.efectiva(c,o)>=2 for o in sol.values()):
            sol[n]=c
            if dfs(i+1): return True
            del sol[n]
    return False
if not dfs(0): raise SystemExit('sin asignación posible: libres=%d, pedidos=%d'%(len(cand),len(lista)))
for n,t in lista: reg[n]=sol[n]; tipo[n]=t
with open(str(R.GLIFOS / 'nombres_registro.txt'),'w') as f:
    f.write(head+'\n')
    for n,c in reg.items(): f.write(f'{n} {c} {tipo.get(n,"")}\n')
cs=list(reg.values()); err=0
for a,b in itertools.combinations(cs,2):
    if V.efectiva(a,b)<2: print('choque',a,b); err+=1
for n,c in reg.items():
    if sum(int(x) for x in c[2:5])%6!=int(c[5]): print('paridad',n,c); err+=1
    for r in RAICES:
        if V.efectiva(c,r)<2: print('raíz',n,c,r); err+=1
print(len(reg),'nombres;','sin errores' if not err else f'{err} ERRORES')
for n in reasignar+[x[0] for x in nuevos]: print(n,reg[n])
