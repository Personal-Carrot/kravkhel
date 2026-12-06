def rotulo(b):
    w=b['w']
    if b.get('band') and not w.startswith('-'): w+='+'+b['band']
    if b.get('ne'): w+={1:'·rha',2:'·tha',3:'·nna'}[b['ne']]
    if b.get('m'): w+='·'+{1:'eth',2:'oth',3:'ith',4:'ash'}[b['m']]
    if b.get('se'): w+='·'+('s' if b['se']==1 else 'r')
    if b.get('sw')==4 and not b.get('num'): w+='+ath'
    return w
