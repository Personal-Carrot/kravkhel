#!/usr/bin/env python3
"""Comprueba un nombre contra la fonotaxis de §17: inventario, núcleo vocálico, ataque y coda, cierre consonántico final."""
import sys,re
DIG=['kh','th']; CONS=set('k g t d p v f s n m l r h'.split())|set(DIG)
VOC=set('aeiou')
SON={'r':4,'l':4,'n':3,'m':3,'s':2,'v':2,'th':2,'f':2,'h':2,'k':1,'t':1,'p':1,'kh':1,'g':1,'d':1}
ATAQUES={('k','r'),('d','r'),('t','r'),('v','r'),('th','r'),('s','k'),('s','t'),('kh','r'),('g','r')}
def tokens(w):
    w=w.lower(); out=[]; i=0
    while i<len(w):
        if w[i:i+2] in DIG: out.append(w[i:i+2]); i+=2
        else: out.append(w[i]); i+=1
    return out
def analiza(w):
    t=tokens(w); prob=[]
    for x in t:
        if x not in CONS and x not in VOC: prob.append(f'«{x}» fuera del inventario')
    # núcleos: cada vocal es núcleo; no diptongos
    for a,b in zip(t,t[1:]):
        if a in VOC and b in VOC: prob.append(f'diptongo/hiato «{a}{b}» (no hay diptongos)')
    # grupos entre vocales
    i=0; sil=[]; 
    # separar en bloques consonánticos entre vocales
    bloques=[]; cur=[]
    for x in t:
        if x in VOC:
            bloques.append(cur); cur=[]
        else: cur.append(x)
    final=cur
    for k,b in enumerate(bloques):
        if k==0:
            if len(b)>2 and not (len(b)==3 and b[0]=='s' and b[1]=='k' and b[2]=='r'): prob.append('ataque inicial de más de 2 consonantes')
            if len(b)==2 and tuple(b) not in ATAQUES: prob.append(f'ataque inicial «{"".join(b)}» no válido')
            continue
        # contacto entre vocales: coda + ataque; se prueba que exista una partición válida
        ok=False
        for cut in range(len(b)+1):
            coda,ata=b[:cut],b[cut:]
            if len(coda)>2 or len(ata)>2: continue
            if len(ata)==2 and tuple(ata) not in ATAQUES: continue
            if len(coda)==2 and not SON[coda[0]]>SON[coda[1]]: continue
            ok=True; break
        if not ok: prob.append(f'contacto «{"".join(b)}» sin partición válida')
    if final:
        if len(final)>2: prob.append('coda final de más de 2 consonantes')
        elif len(final)==2 and not SON[final[0]]>SON[final[1]]: prob.append(f'coda final «{"".join(final)}» ascendente')
    else: prob.append('no cierra con consonante (§17.4)')
    if t and t[0] in VOC: prob.append('inicio vocálico (permitido solo como variante estilística de nombre, §25.3)')
    return prob
if __name__=='__main__':
    for n in sys.argv[1:]:
        p=analiza(n); print(n,'OK' if not p else '; '.join(p))
