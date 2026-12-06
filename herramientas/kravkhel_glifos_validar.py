#!/usr/bin/env python3
"""Validador de logogramas NW del Kravkhel (§9, «Geometría de NW»).

Formato de la tabla (una raíz por línea, '#' = comentario):
    raiz  codigo
donde codigo = seis dígitos r1..r6 con los valores de trazo
(0 vacío, 1 horizontal, 2 vertical, 3 diagonal /, 4 diagonal \\, 5 quebrada).

Reglas que comprueba:
  1. Formato: seis dígitos 0-5.
  2. Marca de familia (r1 r2) coherente con el inicio de la raíz (tabla FAMILIAS).
     Las raíces ordinarias llevan dos trazos de familia no vacíos y al menos
     un trazo de diferenciador (r3-r6): de 3 a 6 trazos en total.
  3. Distancia entre glifos: Hamming sobre las seis ranuras >= 2 entre
     cualquier par; >= 3 entre los pares de RIESGO (seguridad / pares tolerados)
     y entre toda pareja de raíces a un solo segmento fonémico de distancia.
  4. Calcula NW' = 1*r1 + 2*r2 + ... + 6*r6 (el módulo 7 se aplica en la suma global).
Uso: python3 kravkhel_glifos_validar.py tabla.txt
"""
import kravkhel_rutas as R
import sys, itertools, re

# marca de familia (r1,r2) -> nombre.  1=—  2=|  3=/  4=\  5=quebrada
FAMILIAS = {
    'vr': (1,1), 'kr': (2,2), 'sk': (3,3), 'dr': (4,4), 'V': (5,5),   # V = inicio vocálico / emk-
    'th': (1,2), 'gr': (1,3), 'm': (1,4), 'kh': (1,5),
    'v': (2,3),  'tr': (2,4), 'k': (2,5),
    'n': (3,4),  't': (3,5),  's': (4,5),  'st': (4,5),
}
RESERVADAS = {'nombre asignado': (0,5), 'numérico': (2,0)}
ORDEN_ONSET = ('sk','st','th','kr','dr','vr','gr','tr','kh')

# pares que no deben confundirse (distancia de glifo >= 3): pares sueltos y conjuntos completos
RIESGO_PARES = [('vorl','krork'),('mek','tek'),('mek','mer'),('krun','skrun'),('kros','vros'),
          ('sketh','skev'),('drak','dran'),('threl','threv'),('thak','thar'),('nath','vath'),
          ('kralk','drim'),('nork','thut'),('vrurn','skisk'),
          ('vralv','keth'),('tharn','groth'),('skok','dran'),('thol','muth'),
          ('thosk','trosk'),('thulv','trulv')]
RIESGO_CONJUNTOS = [
    ['tral','trern','trosk','trulv'],                       # cardinales
    ['skalk','skest','drirn','drost','vrark','thist'],      # direcciones (§24)
    ['mek','dran','groth'],                                 # estados (§18.1)
    ['vath','vran','skath'],                                # adverbios de tiempo (§7)
    ['tolv','krev','veln'],                                 # deícticos (§7)
    ['as','ul','kel'],                                      # conjunciones (§7)
]
# familias diseñadas (§17.9 d): distancia mínima 2 por construcción, documentada en §9
DISENADAS = [['em','et','ev','emr','etr','evr']]   # persona en r3-r4, número en r5-r6
EXENTOS = set()
for c in DISENADAS:
    for x,y in itertools.combinations(c,2): EXENTOS.add((x,y)); EXENTOS.add((y,x))
RIESGO = set(RIESGO_PARES)
for c in RIESGO_CONJUNTOS:
    for x,y in itertools.combinations(c,2): RIESGO.add((x,y))

def seg(s): return re.findall(r"th|kh|[^aeiou]|[aeiou]",s)
def sd(a,b):
    """distancia de edición sobre segmentos fonémicos (th, kh = un segmento)"""
    a,b=seg(a),seg(b); d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1):
            p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]

def onset(w):
    for o in ORDEN_ONSET:
        if w.startswith(o): return o
    return 'V' if w[0] in 'aeiou' else w[0]

def nwp(code): return sum((i+1)*int(c) for i,c in enumerate(code))
def dist(a,b): return sum(x!=y for x,y in zip(a,b))

CONF={('3','4'),('4','3'),('2','5'),('5','2')}   # trazos que el desgaste puede confundir: / con \\ y vertical con quebrada
def efectiva(a,b): return sum(x!=y and (x,y) not in CONF for x,y in zip(a,b))

def validar(filas):
    err=[]; tabla={}
    for n,(r,c) in enumerate(filas,1):
        if not re.fullmatch(r'[0-5]{6}',c): err.append(f'línea {n}: {r}: formato inválido «{c}»'); continue
        if r in tabla: err.append(f'{r}: repetida'); continue
        tabla[r]=c
        fam=(int(c[0]),int(c[1])); dif=sum(x!=0 for x in c[2:])
        if fam==RESERVADAS['numérico']:
            if len(set(c[2:]))!=1 or c[2]=='0': err.append(f'{r}: glifo numérico corrupto, r3-r6 deben ser cuatro trazos iguales')
            continue
        if fam in RESERVADAS.values(): continue
        esperado=FAMILIAS.get(onset(r))
        if esperado is None: err.append(f'{r}: inicio «{onset(r)}» sin familia'); continue
        if fam!=esperado: err.append(f'{r}: marca de familia {fam} no corresponde a {onset(r)} {esperado}')
        if 0 in fam or dif<1: err.append(f'{r}: necesita familia de 2 trazos y >=1 de diferenciador')
    for (a,ca),(b,cb) in itertools.combinations(tabla.items(),2):
        d=dist(ca,cb)
        if (a,b) in EXENTOS and d>=2: continue
        riesgo=(a,b) in RIESGO or (b,a) in RIESGO or (not a.startswith('_') and sd(a,b)<=1 and re.fullmatch(r'[a-z]+',a) and re.fullmatch(r'[a-z]+',b))
        if riesgo and not ((a,b) in EXENTOS) and efectiva(ca,cb)<2:
            err.append(f'distancia efectiva {efectiva(ca,cb)} (confundiendo / con \\ y vertical con quebrada) entre {a} {ca} y {b} {cb} (par de riesgo, mínimo 2)')
        if d<2 or (riesgo and d<3):
            err.append(f'distancia {d} entre {a} {ca} y {b} {cb}'+(' (par de riesgo, mínimo 3)' if riesgo else ' (mínimo 2)'))
    return tabla,err

if __name__=='__main__':
    entrada = sys.argv[1] if len(sys.argv) > 1 else str(R.GLIFOS / 'glifos_todos.txt')
    filas=[]
    for l in open(entrada, encoding='utf-8'):
        l=l.split('#')[0].strip()
        if l: filas.append(tuple(l.split()[:2]))
    tabla,err=validar(filas)
    print(f'{len(tabla)} glifos; NW′ por raíz:')
    for r,c in tabla.items(): print(f'  {r:10s} {c}  NW′={nwp(c)}  (mod 7 = {nwp(c)%7})')
    print('\n'.join(['ERRORES:']+err) if err else 'Sin errores.')
    sys.exit(1 if err else 0)
