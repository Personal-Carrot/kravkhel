#!/usr/bin/env python3
"""Silabario fonético del Kravkhel (v3.78): sílabas para nombres sin raíces.
Bloque fonético = familia reservada (0,1) + r3 r4 consonante + r5 vocal + r6 modificador.
Uso: from kravkhel_silabario import silabas, bloques ; bloques('ka.e.lan')"""
import re,sys

# clase (r3) x índice (r4); r4 = 0 es «ranura vacía»
CONS=[
 ['p','b','f','v','m','w'],        # 1 labiales
 ['t','d','n','th','dh','ts'],     # 2 dentales / alveolares
 ['k','g','kh','h','x','ng'],      # 3 velares y glotal
 ['s','z','sh','zh','ch','j'],     # 4 sibilantes y africadas
 ['l','r','rr','y','ny',"'"],      # 5 líquidas, deslizada, nasal palatal, oclusión glotal
]
VOC='aeiou'
MOD_V={'':0,':':1,'~':2,'"':3}     # larga, nasal, redondeada anterior (ü ö)
CODIGO={}
for i,fila in enumerate(CONS,1):
    for j,c in enumerate(fila): CODIGO[c]=(i,j)
def cod_cons(c): i,j=CODIGO[c]; return i,j
def codigo(c=None,v=None,m=0):
    """c: consonante o None; v: vocal o None; m: modificador (0-3 de vocal; 1 coda, 2 inicio de grupo)"""
    r3,r4=(CODIGO[c] if c else (0,0)); r5=VOC.index(v)+1 if v else 0
    return f'01{r3}{r4}{r5}{m}'
def nwp(c): return sum((i+1)*int(x) for i,x in enumerate(c))
TOK=sorted(CODIGO,key=lambda x:-len(x))+list(VOC)
def unidades(s):
    out=[];i=0
    while i<len(s):
        for t in TOK:
            if s.startswith(t,i): out.append(t); i+=len(t); break
        else:
            if s[i] in ':~"': out.append(s[i]); i+=1
            else: raise ValueError(f'«{s[i]}» no está en el silabario ({s})')
    return out
def silaba(s):
    """sílaba -> lista de (código, etiqueta)"""
    u=unidades(s); B=[]; i=0
    ons=[]
    while i<len(u) and u[i] in CODIGO: ons.append(u[i]); i+=1
    for c in ons[:-1]: B.append((codigo(c,None,2),c))
    nuc=[]
    while i<len(u) and u[i] in VOC:
        v=u[i]; i+=1; m=0
        if i<len(u) and u[i] in ':~"': m=MOD_V[u[i]]; i+=1
        nuc.append((v,m))
    cod=u[i:]
    if not nuc:
        if len(ons)==1 and not cod: return [(codigo(ons[0],None,1),ons[0])]
        raise ValueError(f'sílaba sin vocal: {s}')
    v,m=nuc[0]; c=ons[-1] if ons else None
    B.append((codigo(c,v,m),(c or '')+v+''.join({1:':',2:'~',3:'"'}.get(m,'') for _ in [0] if m)))
    for v,m in nuc[1:]: B.append((codigo(None,v,m),v))
    for c in cod:
        if c in CODIGO: B.append((codigo(c,None,1),c))
        else: raise ValueError(f'coda inválida: {c} en {s}')
    return B
def bloques(palabra):
    """'ka.e.lan' -> lista de dicts bloque (arco rojo, ligadura de nombre)"""
    res=[]
    for s in palabra.lower().split('.'):
        for c,l in silaba(s): res.append(dict(w=l,c=c,arc=True))
    for b in res[:-1]: b['arcnext']=True
    return res
if __name__=='__main__':
    for p in sys.argv[1:]: print(p,[(c,l) for s in p.split('.') for c,l in silaba(s)])
