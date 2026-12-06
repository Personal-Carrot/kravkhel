#!/usr/bin/env python3
"""Valida la banda de derivación (§9) y su ampliación (v3.88). Código (b1,b2,b3): b3=(b1+b2) mod 5 si todos los
dígitos son 0-4, y mod 7 si algún dígito es 5 o 6. Distancia >= 2; β (1-6) distinto en toda pareja a distancia 2;
ninguna alteración de una celda (7 estados) da otro código válido.
Uso: python3 kravkhel_banda_validar.py banda_derivacion.txt [banda_reservas.txt]"""
import sys,itertools
import kravkhel_rutas as R
entradas = sys.argv[1:] or [str(R.GLIFOS / 'banda_derivacion.txt'), str(R.GLIFOS / 'banda_reservas.txt')]
f=[]
for a in entradas: f+=[l.split('#')[0].split() for l in open(a,encoding='utf-8')]
f=[x for x in f if len(x)>=3]
cod={s:tuple(int(c) for c in c3) for s,c3,_ in f}; beta={s:int(b) for s,_,b in f}
err=[]
for s,c in cod.items():
    m=7 if max(c)>=5 else 5
    if max(c[:2])>=5 or max(c)>=5:
        if c[2]!=(c[0]+c[1])%7: err.append(f'{s}: b3 incorrecto (mod 7)')
    elif c[2]!=(c[0]+c[1])%5: err.append(f'{s}: b3 incorrecto (mod 5)')
    if not 1<=beta[s]<=6: err.append(f'{s}: β fuera de 1-6')
for (a,ca),(b,cb) in itertools.combinations(cod.items(),2):
    d=sum(x!=y for x,y in zip(ca,cb))
    if d<2: err.append(f'distancia {d}: {a} {b}')
    if d==2 and beta[a]==beta[b]: err.append(f'β igual a distancia 2: {a} {b}')
valid=set(cod.values())
bad=sum(1 for c in valid for i in range(3) for v in range(7) if v!=c[i] and tuple(c[:i])+(v,)+tuple(c[i+1:]) in valid)
if bad: err.append(f'{bad} cambios de una celda dan otro código válido')
print(len(cod),'marcas;',('ERRORES:\n'+'\n'.join(err)) if err else 'Sin errores.')
