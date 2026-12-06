import sys
import kravkhel_rutas as RUTAS
from kravkhel_bloques import sello_bloque
from kravkhel_estampa import png
import kravkhel_puntua as U
tab={l.split()[0]:l.split()[1] for l in open(str(RUTAS.GLIFOS / 'glifos_todos.txt')) if l.strip() and not l.startswith('#')}
tab['unidad']='201111'; tab['thurk']='204444'; tab['skolv']='203333'
NOMBRES={'Krunev':'052150'}
def R(w,root,**k): return dict(w=w,c=tab[root],**k)
def V(w,root,**k): return dict(w=w,c=tab[root],**k)
def NUM(w,mag,m,band=None,**k): return dict(w=w,c=tab[mag],num=True,sw=m,band=band,**k)
def EXTRA(w,band,**k): return dict(w=w,c='000000',band=band,**k)
def nombre(bl):  # arco sobre un grupo de bloques
    for i,b in enumerate(bl):
        b['arc']=True
        if i<len(bl)-1: b['arcnext']=True; b['lig']=b.get('lig') or 'baja'
    return bl
G,L,BEN,DOM=1,2,3,4
P=[]
P.append(dict(t='1 · Encabezado y primera oración',bloques=
 [R('tek-tha','tek',ne=2)]+
 nombre([R('Threlvar','threl',band='var'),EXTRA('-an','an')])+
 [dict(R('threlkav','threl',band='av'))]+
 nombre([R('Vrekis','vrek',band='is')])+
 [R('nathrek-s','nathrek',se=1,lig='alta'),R('-v','ev',sw=G)]+
 [R('vros-orv','vros',band='orv')]+
 nombre([R('Skornthak','skorn',band='thak'),EXTRA('-orv','orv',sw=DOM)])))
P.append(dict(t='2 · Cadena numérica, eco y escasez',bloques=
 [R('vros','vros'),NUM('lask·e-thurk','thurk',3),NUM('dok·a-skolv','skolv',2),R('vath','vath'),NUM('lask (eco)','unidad',3),R('mek-s','mek',se=1),
  R('threv','threv'),R('ek-','ek',lig='alta'),R('thol','thol'),
  R('vros-om','vros',band='om'),NUM('lask-or','unidad',3,band='or'),R('nrath-','nrath',lig='baja'),R('-nath','nath'),R('dran-s','dran',se=1),
  NUM('il','unidad',1),R('skir','skir'),NUM('lask','unidad',3)]))
dn=NOMBRES['Krunev']
P.append(dict(t='3 · Instrumento asignado',bloques=
 nombre([R('Krunev-ath','krun',band='ev',sw=DOM)])+
 [R('thakorn-','thak',band='orn',lig='baja'),EXTRA('-nak','nak'),R('threl','threl'),R('groth-s','groth',se=1)]))
P.append(dict(t='4 · Testimonio de los guerreros',bloques=
 [R('tek-tha','tek',ne=2),R('thakav-','thak',band='av',lig='baja'),R('-kel','kel',sw=G),
  R('vros-orv-','vros',band='orv',lig='baja'),EXTRA('-an','an'),
  R('thrun-s','thrun',se=1,lig='alta'),R('-v','ev',sw=G),
  R('thosk-s','thosk',se=1,lig='alta'),R('-nat-','nath',lig='alta'),R('-vr','evr',sw=G),
  R('tron','tron'),R('threv','threv'),R('groth-s','groth',se=1,lig='alta'),R('-ev','ev',sw=L)]))
P.append(dict(t='5 · Condicional',bloques=
 [R('mer','mer'),R('ek-','ek',lig='alta'),R('tek-nna','tek',ne=3),R('threv','threv'),
  R('skath-','skath',lig='baja'),R('vel-an','vel',band='an'),NUM('il-or','unidad',1,band='or'),R('nrath-','nrath',lig='baja'),R('-nath-an','nath',band='an'),
  R('mer-','mer',lig='alta'),R('tron','tron'),R('vros-orv','vros',band='orv'),R('groth-nna-s','groth',ne=3,se=1)]))
P.append(dict(t='6 · Cierre',bloques=[R('threl-s','threl',se=1,lig='alta'),R('-m','em',sw=G),R('vath','vath')]))

def ins(sec,tras,kind,n=0):
    bl=P[sec]['bloques']; idx=[i for i,b in enumerate(bl) if b.get('w')==tras]
    bl.insert(idx[n]+1,{'punt':kind})
# sección 1: una oración
ins(0,'-orv','fin')
# sección 2 (hay un duplicado accidental de esta sección en la lista: se elimina)
P[:]=[p for i,p in enumerate(P) if not (i>0 and p['t']==P[i-1]['t'])]
sec2=[i for i,p in enumerate(P) if p['t'].startswith('2')][0]
ins(sec2,'mek-s','fin'); ins(sec2,'thol','pausa'); ins(sec2,'dran-s','cita'); ins(sec2,'lask','fin',n=-1) if False else None
bl=P[sec2]['bloques']; bl.append({'punt':'fin'})
s3=[i for i,p in enumerate(P) if p['t'].startswith('3')][0]; P[s3]['bloques'].append({'punt':'fin'})
s4=[i for i,p in enumerate(P) if p['t'].startswith('4')][0]; ins(s4,'-an','pausa'); ins(s4,'-vr','cita'); P[s4]['bloques'].append({'punt':'fin'})
s5=[i for i,p in enumerate(P) if p['t'].startswith('5')][0]; ins(s5,'threv','pausa'); ins(s5,'-nath-an','pausa'); P[s5]['bloques'].append({'punt':'fin'})
s6=[i for i,p in enumerate(P) if p['t'].startswith('6')][0]; ins(s6,'vath','fin'); P[s6]['bloques'].append({'punt':'doc'})
U.render(P,str(RUTAS.LAMINAS / 'informe.svg'),Q=90,POR=8,titulo='Informe de auditoría (texto 1) · registro formal · con puntuación')
png(str(RUTAS.LAMINAS / 'informe.svg'),str(RUTAS.LAMINAS / 'informe.png'))
print(sum(1 for p in P for b in p['bloques'] if b.get('punt')),'marcas',sum(1 for p in P for b in p['bloques'] if not b.get('punt')),'bloques')
