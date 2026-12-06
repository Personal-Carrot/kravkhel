#!/usr/bin/env python3
"""Sello del núcleo (§9): Glifo = (NW' + 2*NE + 3*SE + 4*SW + 5*beta + 6*M) mod 7.
NW' = suma de (ranura i)*(trazo i) sobre r1..r6. NE tiempo (1 remoto,2 reciente,3 futuro,0 presente),
SE aspecto (1 completado,2 en curso,0 ninguno), SW rol (1 agente,2 paciente,3 benefactor,4 posesión),
beta de la banda (0-6), M modal (1 eth,2 oth,3 ith,4 ash; 0 ninguno).
    python3 kravkhel_sello.py CODIGO [ne se sw beta M]
    python3 kravkhel_sello.py --verificar   (detección exhaustiva de cambios de un campo)"""
import sys
def nwp(c): return sum((i+1)*int(x) for i,x in enumerate(c))
def sello(c,ne=0,se=0,sw=0,beta=0,m=0): return (nwp(c)+2*ne+3*se+4*sw+5*beta+6*m)%7
def verificar():
    import itertools
    fallos=0
    for campo,peso,rango in (('NE',2,range(0,4)),('SE',3,range(0,3)),('SW',4,range(0,5)),('beta',5,range(0,7)),('M',6,range(0,5))):
        for a,b in itertools.permutations(rango,2):
            if (peso*(a-b))%7==0: fallos+=1
    for r in range(1,7):
        for a,b in itertools.permutations(range(0,6),2):
            if (r*(a-b))%7==0: fallos+=1
    print('fallos de un solo campo:',fallos)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--verificar': verificar()
    elif len(sys.argv)>1:
        a=[int(x) for x in sys.argv[2:]]+[0]*5
        print(sello(sys.argv[1],*a[:5]))
    else: print(__doc__)
