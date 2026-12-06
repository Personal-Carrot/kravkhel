import re,collections
import kravkhel_rutas as R
SRC=str(R.GRAMATICA)
src=open(SRC).read().split('\n')
glifos={l.split()[0]:l.split()[1] for l in open(str(R.GLIFOS / 'glifos_todos.txt')) if l.strip() and not l.startswith('#')}
CL={'verbo','sustantivo','adjetivo','adverbio','expresión','verbo/sustantivo','sustantivo/verbo','sustantivo / verbo','verbo / sustantivo','verbo/adjetivo/cuantificador','sustantivo/adjetivo','raíz','verbo/adjetivo','conjunción','pronombre'}
sec=''; E=collections.defaultdict(list)
def clean(t): return re.sub(r'\*+','',t).strip(' .')
for ln in src:
    m=re.match(r'^## (\d+)\.',ln)
    if m: sec=m.group(1); continue
    m=re.match(r'^\*\*([a-z][a-z-]*)\*\*\s*\|\s*_([^_]+)_\s*\|\s*(.+)$',ln)
    if m: E[m.group(1)].append((sec,m.group(2).strip(),clean(m.group(3)),1)); continue
    if ln.startswith('|') and sec:
        c=[x.strip() for x in ln.strip().strip('|').split('|')]
        m=re.fullmatch(r'\*{1,2}([a-z][a-z-]*)\*{1,2}',c[0])
        if m and len(c)>=2 and m.group(1) not in('forma','raíz'):
            cls='';g=c[1]
            if g in CL and len(c)>=3: cls,g=g,c[2]
            if re.fullmatch(r'[0-9]{6}',g) : continue
            E[m.group(1)].append((sec,cls,clean(g)[:100],0))
for k in list(E):
    if len(k)<2 or all(g.startswith('[') for _,_,g,_ in E[k]): del E[k]
MANUAL={'sil':('partícula','Prefijo interrogativo polar (§6)'),'unidad':('numeral','Unidad (bloque numérico, §14.7)'),'vrek5':('numeral','Cinco (§14.2)'),'skolv':('numeral','25 (§14.3)'),'thurk':('numeral','125 (§14.3)'),'dralesk':('numeral','625 (§14.3)')}
MANUAL.update({'stulkorn':('sustantivo','Prenda, ropa: stulk + -orn (§34)'),'stirnav':('sustantivo','Jugador: stirn + -av (§34)'),'stirnorn':('sustantivo','Ficha, juguete: stirn + -orn (§34)'),'stirnnel':('sustantivo','Partida, juego como actividad: stirn + -nel (§34)'),'graskvros':('sustantivo','Sal: grask + vros (§34)'),'maskorn':('sustantivo','Árbol, madera: mask + -orn (§35)'),'Druskis':('sustantivo','Flor de escoria: drusk + -is (§35)'),'skevakh':('sustantivo','Arma de perforación: skev + -akh (§39)'),'nrathon':('sustantivo','Hora: nrath + -on, 1/25 del día completo (§40)'),'vamkakh':('sustantivo','Arco, ballesta: vamk + -akh (§38)'),'vamkorn':('sustantivo','Flecha, proyectil: vamk + -orn (§38)'),'tharnorn':('sustantivo','Martillo civil: tharn + -orn (§38)'),'krolvorn':('sustantivo','Mueble: krolv + -orn (§38)')})
for k,(c,g) in MANUAL.items(): E[k].append(('',c,g,1))
out=[f'# Diccionario Kravkhel — consolidado desde la gramática {R.GRAMATICA.stem.rsplit("_",1)[-1]}','',f'Generado de la gramática. Formas: {len(E)}. Entre corchetes, el código de glifo de raíz (§9); «—» = forma derivada o sin glifo propio. Las remisiones §N indican la sección donde se define.','']
letters=collections.defaultdict(list)
for k in sorted(E,key=lambda s:(s.replace('th','t~').replace('kh','k~'))):
    letters[k[0].upper()].append(k)
for L in sorted(letters):
    out+=[f'## {L}','']
    for k in letters[L]:
        v=E[k]; seen=[];
        for s,c,g,f in sorted(v,key=lambda x:-x[3]):
            key=(g[:40]);
            if any(g[:40]==x[2][:40] for x in seen): continue
            seen.append((s,c,g,f))
        gl=glifos.get(k,'—')
        sens='; '.join((f'{g} (§{s})' if s else g)+(f' [{c}]' if c else '') for s,c,g,f in seen[:4])
        out.append(f'- **{k}** [{gl}] — {sens}')
    out.append('')
open(str(R.DICCIONARIO),'w').write('\n'.join(out))
print(len(E),'entradas')
nog=[k for k in E if k not in glifos]; print('sin glifo',len(nog))
