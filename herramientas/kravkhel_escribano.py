#!/usr/bin/env python3
"""Escribano: pasa una línea kravkhel a bloques cuadrantales según §9 y avisa de las lagunas.
Uso: from kravkhel_escribano import escribe ; bloques,lagunas = escribe('krork vrark-an, thak-r-t.')"""
import kravkhel_rutas as R
import sys,re,hashlib,itertools

import kravkhel_bloques as K
TAB={l.split()[0]:l.split()[1] for l in open(str(R.GLIFOS / 'glifos_todos.txt')) if l.strip() and not l.startswith('#') and len(l.split()[1])==6}
NUM={'il':1,'dok':2,'lask':3,'sern':4}
MAG={'vrek':'202222','a-skolv':'203333','e-thurk':'204444','u-dralesk':'205555','skolv':'203333','thurk':'204444','dralesk':'205555'}
UNI='201111'
NE={'rha':1,'tha':2,'nna':3}; MOD={'eth':1,'oth':2,'ith':3,'ash':4}
AG={'m':'em','t':'et','v':'ev','mr':'emr','tr':'etr','vr':'evr'}; PAT=set(AG.values())
BAND=set(K.BANDA)
NOMBRES={}
REGISTRO={l.split()[0]:l.split()[1] for l in open(str(R.GLIFOS / 'nombres_registro.txt')) if l.strip() and not l.startswith('#')}
def codigo_nombre(n):
    if n in REGISTRO: return REGISTRO[n]
    if n in NOMBRES: return NOMBRES[n]
    h=int(hashlib.md5(n.encode()).hexdigest(),16)
    for k in range(5000):
        c='05'+''.join(str(1+((h>>(3*i+k))%5)) for i in range(4))
        if all(sum(a!=b for a,b in zip(c,o))>=3 for o in NOMBRES.values()) and c not in TAB.values():
            NOMBRES[n]=c; return c
SEGESP={'graskvar':[('r','grask'),('b','var')],'skornthulv':[('r','skorn'),('r','thulv')],'khomvros':[('r','khom'),('r','vros')],'thrulkorv':[('r','thrulk'),('b','orv')],'velkrath':[('r','vel'),('r','krath')],'graskvarath':[('r','grask'),('b','var'),('b','ath')],'skornthulvath':[('r','skorn'),('r','thulv'),('b','ath')],'thrulkorvath':[('r','thrulk'),('b','orv'),('b','ath')],'khomvrosath':[('r','khom'),('r','vros'),('b','ath')],'krilon':[('r','kril'),('b','orn')],'krevanav':[('r','krevan'),('b','av')],'meknathorv':[('r','mek'),('r','nath'),('b','orv')],'drethvalath':[('r','dreth'),('b','val'),('b','ath')],'krolvis':[('r','krolv'),('b','is')],'emkethav':[('r','emk'),('b','eth'),('b','av')],'drevon':[('r','drev'),('b','orn')],'gristav':[('r','grist'),('b','av')],'teknel':[('r','tek'),('b','nel')],'strelvav':[('r','strelv'),('b','av')],'strelvorn':[('r','strelv'),('b','orn')],'strelveth':[('r','strelv'),('b','eth')],'strelvis':[('r','strelv'),('b','is')],'stothav':[('r','stoth'),('b','av')],'stothorn':[('r','stoth'),('b','orn')],'thosketh':[('r','thosk'),('b','eth')],'khomav':[('r','khom'),('b','av')],'khomorv':[('r','khom'),('b','orv')],'khomnel':[('r','khom'),('b','nel')],'khomis':[('r','khom'),('b','is')],'thasrath':[('r','thas'),('r','krath')],'irath':[('b','ir'),('r','krath')],'vruthar':[('r','vruth'),('r','thar')],'emketh':[('r','emk'),('b','eth')],'emkthrav':[('r','emk'),('r','thravek')],'threldrav':[('r','threl'),('r','dravik')],'emkkrunath':[('r','emk'),('r','krun')],'krunethval':[('r','krun'),('b','eth'),('b','val')],'thakethrel':[('r','thak'),('b','eth'),('b','rel')],'threlkav':[('r','threl'),('b','av')],'vrekon':[('r','vrek'),('b','orn')],'nrathon':[('r','nrath'),('b','orn')],'thakvel':[('r','thak'),('r','vel')],'graskon':[('r','grask'),('b','orn')],'tharkrolv':[('r','thar'),('r','krolv')],'tharthrel':[('r','thar'),('r','threl')],'threlval':[('r','threl'),('b','val')],'drethval':[('r','dreth'),('b','val')],'krunathav':[('r','krun'),('b','ath'),('b','av')],'krolvav':[('r','krolv'),('b','av')],'threlvalath':[('r','threl'),('b','val'),('b','ath')],'vrakhtorm':[('r','vrakh'),('r','torm')],'tolval':[('r','tolv'),('b','val')],'tolvalath':[('r','tolv'),('b','val'),('b','ath')],'skulnath':[('r','skuln'),('r','nath')],'meknathav':[('r','mek'),('r','nath'),('b','av')],'emkav':[('r','emk'),('b','av')],'nathav':[('r','nath'),('b','av')],'kranethnel':[('r','kraneth'),('b','nel')],'dranorv':[('r','dran'),('b','orv')],'thoskorn':[('r','thosk'),('b','orn')],'nalkav':[('r','nalk'),('b','av')],'nalkisath':[('r','nalk'),('b','is'),('b','ath')],'grothnel':[('r','groth'),('b','nel')],'maskav':[('r','mask'),('b','av')],'tharnav':[('r','tharn'),('b','av')],'stulkav':[('r','stulk'),('b','av')],'maskornav':[('r','mask'),('b','orn'),('b','av')],'drakav':[('r','drak'),('b','av')],'drilvorv':[('r','drilv'),('b','orv')],'threskorn':[('r','thresk'),('b','orn')],'thelkath':[('r','thelk'),('b','ath')],'skokthelk':[('r','skok'),('r','thelk')],'vrurnthelk':[('r','vrurn'),('r','thelk')],'krumkthelk':[('r','krumk'),('r','thelk')],'skerkgrask':[('r','skerk'),('r','grask')],'vruthisath':[('r','vruth'),('b','is'),('b','ath')],'threlnakav':[('r','threl'),('b','nak'),('b','av')],'thakethis':[('r','thak'),('b','eth'),('b','is')],'thakethsilk':[('r','thak'),('b','eth'),('b','silk')]}
def segmenta(s):
    if s in SEGESP: return SEGESP[s]
    """s sin guiones -> lista de ('r',raiz) / ('b',sufijo) o None"""
    if s in TAB: return [('r',s)]
    res=None
    for i in range(1,len(s)):
        a,b=s[:i],s[i:]
        if a in TAB:
            rest=segmenta(b) if b not in BAND else [('b',b)]
            if rest and (res is None or len(rest)<len(res)-1): res=[('r',a)]+rest
            if res and all(x[0]=='r' for x in res) is False and len(res)==2: pass
    return res
def blk(w,c,**k): d=dict(w=w,c=c); d.update(k); return d
MULT=('il','dok','lask','sern'); PREF={'a':'skolv','e':'thurk','u':'dralesk'}; MAGNOM={'skolv':'a-skolv','thurk':'e-thurk','dralesk':'u-dralesk'}
def numruns(toks):
    """agrupa cifras compuestas (multiplicador x magnitud) en una sola marca ('#N',[bloques])"""
    out=[];i=0;n=len(toks)
    def esnum(t): return t in MULT or t=='vrek' or t in PREF or t=='en'
    while i<n:
        t=toks[i]
        if not (t in MULT or t=='vrek' or (t in PREF and i+1<n and toks[i+1]==PREF[t])):
            out.append(t); i+=1; continue
        # solo agrupa si hay magnitud (vrek, a-/e-/u-) en la cifra; si no, deja el término suelto
        j=i; terms=[]
        while j<n and esnum(toks[j]):
            t=toks[j]
            if t=='en': j+=1; continue
            if t in MULT and j+1<n and toks[j+1]=='vrek': terms.append(('vrek',NUM[t])); j+=2; continue
            if t in MULT and j+2<n and toks[j+1] in PREF and toks[j+2]==PREF[toks[j+1]]: terms.append((MAGNOM[toks[j+2]],NUM[t])); j+=3; continue
            if t in PREF and j+1<n and toks[j+1]==PREF[t]: terms.append((MAGNOM[toks[j+1]],1)); j+=2; continue
            if t=='vrek': terms.append(('vrek',1)); j+=1; continue
            if t in MULT: terms.append((t,None)); j+=1; continue
            break
        if not any(k!=t2 and True for k,t2 in [(x[0],None) for x in terms]) : pass
        if any(x[0] in MAG for x in terms) or len(terms)>1:
            out.append(('#N',terms)); i=j
        else:
            out.append(toks[i]); i+=1
    return out
def palabra(w,lag):
    """w: una palabra (con guiones) -> lista de bloques"""
    nombre=w[:1].isupper(); orig=w; w=w.lower(); toks=numruns(w.split('-'))
    B=[]; verbal=False
    def ultimo(): return B[-1] if B else None
    def raiz_bloque(t,nm=None):
        if t in NUM: return blk(t,UNI,num=True,sw=NUM[t],_n=True)
        return blk(nm or t,TAB[t],_r=True)
    # expandir tokens sin guion que sean compuestos
    exp=[]
    for t in toks:
        if isinstance(t,tuple): exp.append(t); continue
        if t in TAB or t in NUM or t in NE or t in MOD or t in AG or t in BAND or t in ('s','r','nat','vor','ath','ek','or'): exp.append(t); continue
        seg=segmenta(t)
        if seg: exp+= [x[1] for x in seg]
        else: lag.append(f'sin glifo/segmentación: «{t}» (en {orig})'); exp.append('?'+t)
    toks=exp
    for i,t in enumerate(toks):
        sig=toks[i+1:]
        if isinstance(t,tuple):
            for k,m in t[1]:
                if k in MAG: B.append(blk(k,MAG[k],num=True,sw=m))
                else: B.append(blk(k,UNI,num=True,sw=NUM[k]))
            continue
        if t.startswith('?'): B.append(blk(t[1:],'000000',_x=True)); continue
        if nombre and i==0 and not (t in TAB):  # nombre
            pass
        if t in ('ek','sil') and i==0 and len(toks)>1: B.append(blk(t+'-',TAB[t],lig='alta')); continue
        if t in NE and B: ultimo()['ne']=NE[t]; verbal=True; continue
        if t in MOD and any(x in ('s','r') for x in sig): ultimo()['m']=MOD[t]; verbal=True; continue
        if t in ('s','r') and B: ultimo()['se']=1 if t=='s' else 2; verbal=True; continue
        if t=='nat' or t=='vor':
            if B: B[-1]['lig']='alta'
            B.append(blk('-'+t+'-',TAB['nath' if t=='nat' else 'vorl'])); continue
        if verbal and t in AG:
            if B: B[-1]['lig']='alta'
            B.append(blk('-'+t,TAB[AG[t]],sw=1)); continue
        if verbal and t in PAT:
            if B: B[-1]['lig']='alta'
            B.append(blk('-'+t,TAB[t],sw=2)); continue
        if t=='ath' and B: ultimo()['sw']=4; continue
        if t=='or' and B and B[-1].get('num'): B[-1]['band']='or'; continue
        if t=='kel' and B: B[-1]['lig']='baja'; B.append(blk('-kel',TAB['kel'],sw=1)); lag.append(f'-kel: rol de SW asumido agente (en {orig})') if False else None; continue
        if t in BAND and t not in TAB and not B and i==0 and len(toks)>1 and toks[1] in TAB:
            B.append(blk('-'+t,'000000',band=t,_extra=True,lig='baja')); continue
        if t in BAND and B and not (t in TAB and t not in ('an','el','sk','om','ir','is','ev')):
            u=ultimo()
            if u.get('band') or u.get('sw') in (4,):
                B[-1]['lig']='baja'; B.append(blk('-'+t,'000000',band=t,_extra=True))
            else:
                u['band']=t
            continue
        if t in NUM:
            B.append(blk(t,UNI,num=True,sw=NUM[t])); continue
        if t=='vrek' and (any(x in NUM or x=='or' for x in toks) ):
            B.append(blk('vrek',MAG['vrek'],num=True,sw=1)); continue
        if t in TAB:
            if B and B[-1].get('_r') and not B[-1].get('se') and not B[-1].get('band'): B[-1]['lig']='baja'
            B.append(raiz_bloque(t)); continue
        B.append(blk(t,'000000',_x=True)); lag.append(f'token no resuelto: «{t}» en {orig}')
    if nombre:
        for b in B:
            if not b.get('_x'): b['arc']=True
        for b in B[:-1]:
            if b.get('arc'): b['arcnext']=True
    return B
FONETICOS={'athvaron':'ath.va.ron','velaran':'ve.la.ran'}   # sílabas explícitas (§36) de los nombres sin registro
def escribe(linea):
    lag=[]; out=[]
    for p in re.findall(r"[^\s]+",re.sub(r"[.,;:?!«»—*]"," ",linea)):
        if re.fullmatch(r'[—-]+',p): continue
        w=p
        b=palabra(w,lag)
        # nombres sin segmentación completa -> nombre asignado
        if w[:1].isupper() and any(x.get('_x') for x in b):
            lag[:]=[l for l in lag if f'(en {w})' not in l and w not in l]
            partes=w.lower().split('-'); base=partes[0]
            if base.capitalize() not in REGISTRO and base in FONETICOS:
                import kravkhel_silabario as SIL
                nb=[]
                for x in SIL.bloques(FONETICOS[base]): nb.append(blk(x['w'],x['c'],arc=True))
                for q in nb[:-1]: q['arcnext']=True
                c='fonético '+FONETICOS[base]
                for tt in partes[1:]:
                    if tt=='ath': nb[-1]['sw']=4
                    elif tt in K.BANDA:
                        if nb[-1].get('band') or nb[-1].get('sw')==4: nb[-1]['lig']='baja'; nb[-1]['arcnext']=True; nb.append(blk('-'+tt,'000000',band=tt,arc=True))
                        else: nb[-1]['band']=tt
                lag.append(f'nombre fonético (§36): {base.capitalize()} {FONETICOS[base]}')
                b=nb
                if b and b[-1].get('lig'): b[-1].pop('lig')
                for x in b: x['_pal']=w
                if b: b[-1]['_fin']=True
                out+=b; continue
            c=codigo_nombre(base.capitalize())
            nb=[blk(base.capitalize(),c,arc=True)]
            rest=[]
            for t in partes[1:]:
                if t=='ath': nb[-1]['sw']=4
                elif t in K.BANDA:
                    if nb[-1].get('band') or nb[-1].get('sw')==4: nb[-1]['lig']='baja'; nb[-1]['arcnext']=True; nb.append(blk('-'+t,'000000',band=t,arc=True))
                    else: nb[-1]['band']=t
            lag.append(f'nombre asignado (familia 05): {base.capitalize()} {c}')
            b=nb
        if b and b[-1].get('lig'): b[-1].pop('lig')
        for x in b: x['_pal']=w
        if b: b[-1]['_fin']=True
        out+=b
    return out,lag
