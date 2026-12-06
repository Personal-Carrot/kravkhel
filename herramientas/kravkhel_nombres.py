#!/usr/bin/env python3
"""Registro de nombres asignados (familia 05): asigna códigos, valida y escribe nombres_registro.txt.
Regla: 05 + r3 r4 r5 (0-5) + r6 = (r3+r4+r5) mod 6  -> distancia >= 2 entre nombres; distancia efectiva >= 2 entre nombres y contra todas las raíces."""
import kravkhel_rutas as R
import sys,re,hashlib,itertools

import kravkhel_glifos_validar as V
TAB={}
for l in open(str(R.GLIFOS / 'glifos_todos.txt')):
    p=l.split()
    if len(p)>=2 and len(p[1])==6 and p[1].isdigit() and not p[0].startswith('#'): TAB[p[0]]=p[1]
RAICES=[c for n,c in TAB.items() if not c.startswith('05')]
s=open(str(R.GRAMATICA)).read()
def tabla(a,b):
    i=s.index(a); j=s.index(b,i); return re.findall(r'^\| \*\*([A-Z][a-z]+)\*\* \|',s[i:j],re.M)
comunes=tabla('### 25.3','### 25.4'); dinasticos=tabla('### 25.4','### 25.5')
extra=[('Dravan','común fonético'),('Kraven','glosónimo (opaco)'),('Varkhan','dinástico')]
nombres=[(n,'común fonético') for n in comunes]+[(n,'dinástico') for n in dinasticos]+extra
def ef(a,b): return V.efectiva(a,b)
def asigna():
    reg={}
    for n,t in nombres:
        h=int(hashlib.md5(n.encode()).hexdigest(),16)
        for k in range(1296):
            x=(h+k*7)%216; r3,r4,r5=x//36,(x//6)%6,x%6; r6=(r3+r4+r5)%6
            c=f'05{r3}{r4}{r5}{r6}'
            if '0'*4==c[2:]: continue
            if all(ef(c,o)>=2 for o in reg.values()) and all(ef(c,r)>=2 for r in RAICES): reg[n]=c; break
        else: raise SystemExit('sin código para '+n)
    return reg
if __name__=='__main__':
    reg=asigna(); tipo=dict(nombres)
    with open(str(R.GLIFOS / 'nombres_registro.txt'),'w') as f:
        f.write('# nombre glifo registro (familia 05; r6 = (r3+r3+r5) mod 6 ; distancia efectiva >= 2)\n'.replace('r3+r3','r3+r4'))
        for n,c in reg.items(): f.write(f'{n} {c} {tipo[n]}\n')
    # comprobaciones
    cs=list(reg.values()); ok=True
    for a,b in itertools.combinations(cs,2):
        if ef(a,b)<2: print('choque',a,b); ok=False
    for c in cs:
        if sum(int(x) for x in c[2:5])%6!=int(c[5]): print('paridad',c); ok=False
        for r in RAICES:
            if ef(c,r)<2: print('choque con raíz',c,r); ok=False
    print(len(reg),'nombres;', 'sin errores' if ok else 'ERRORES'); print(' '.join(f'{n}:{c}' for n,c in list(reg.items())[:6]),'…')
