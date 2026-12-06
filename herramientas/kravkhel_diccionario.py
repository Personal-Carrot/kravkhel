import re,collections,sys
import kravkhel_rutas as R
src=open(sys.argv[1] if len(sys.argv)>1 else str(R.GRAMATICA)).read().split('\n')
glifos={l.split()[0]:l.split()[1] for l in open(str(R.GLIFOS / 'glifos_todos.txt')) if l.strip() and not l.startswith('#')}
sec=''; E=collections.defaultdict(list)
for ln in src:
    m=re.match(r'^## (\d+)\.',ln)
    if m: sec=m.group(1); continue
    m=re.match(r'^\*\*([a-z][a-z-]*)\*\*\s*\|\s*_([^_]+)_\s*\|\s*(.+)$',ln)
    if m: E[m.group(1)].append((sec,m.group(2).strip(),m.group(3).strip(),'ficha')); continue
    m=re.match(r'^\|\s*\*{1,2}([a-z][a-z-]*)\*{1,2}\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|',ln)
    if m and sec and m.group(1) not in('forma','raíz'):
        E[m.group(1)].append((sec,'',m.group(2).strip()[:90],'tabla'))
print(len(E),'formas',sum(len(v) for v in E.values()),'apariciones')
fich={k for k,v in E.items() if any(x[3]=='ficha' for x in v)}
print('con ficha',len(fich))
print('glifos sin entrada:',[g for g in glifos if g not in E][:60])

# multiples glosas distintas con ficha
print('\nFORMAS CON VARIAS FICHAS (posibles homónimos o contradicciones):')
for k in sorted(E):
    f=[x for x in E[k] if x[3]=='ficha']
    if len(f)>1:
        print(' ',k)
        for x in f: print('     §'+x[0],x[1],'|',x[2][:80])
