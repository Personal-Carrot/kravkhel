#!/usr/bin/env python3
"""Piel «estampa» (v3.58): tinta negra (contenido) y roja (sello, ligadura de cadena), sello sólido con cara de dado,
rayo horizontal para la quebrada, ligadura de cadena por el centro entre sellos, ligadura de palabra en el borde inferior."""
import sys
import kravkhel_estilo2 as E, kravkhel_bloques as K
P=E.PAL['estampa']
FILTRO='<defs><filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2"/></filter></defs>'
def svg(W,H): return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',FILTRO,f'<rect width="100%" height="100%" fill="{P["bg"]}"/>']
def render(parrafos,salida,Q=90,POR=8,titulo=''):
    BW=2*Q+26; RH=2*Q+150; k=Q/96
    filas=[]
    for p in parrafos:
        cur=[]
        for b in p['bloques']:
            cur.append(b)
            if len(cur)==POR: filas.append((p['t'],cur)); cur=[]
        if cur: filas.append((p['t'],cur))
    W=40+POR*BW; H=120+len(filas)*RH
    o=svg(W,H); tx=[]
    tx.append(f'<text x="20" y="28" fill="{P["txt"]}" font-size="20" font-family="Georgia,serif">{titulo}</text>')
    o.append('<g filter="url(#rough)">'); tabla=[]; last=None
    for r,(t,bl) in enumerate(filas):
        y0=150+r*RH
        if t!=last: tx.append(f'<text x="20" y="{y0-62}" fill="{P["red"]}" font-size="18" font-family="Georgia,serif" font-style="italic">{t}</text>'); last=t
        pos=[30+i*BW for i in range(len(bl))]
        for i,b in enumerate(bl):
            s=E.bloque(o,pos[i],y0,b,Q,P); b['sello']=s; tabla.append((b['w'],b['c'],b.get('band'),s))
            tx.append(f'<text x="{pos[i]+Q}" y="{y0+2*Q+58}" fill="{P["txt"]}" font-size="{round(13*Q/72)}" text-anchor="middle" font-family="Georgia,serif">{b["w"]}</text>')
        for i,b in enumerate(bl[:-1]):
            l=b.get('lig'); R=28*k
            if l=='alta': E.ligadura_central(o,pos[i]+Q+R-2,pos[i+1]+Q-R+2,y0+Q,P,k)
            elif l=='baja': E.ligadura_palabra(o,pos[i]+Q,pos[i+1]+Q,y0+2*Q+4,P,k)
        i=0
        while i<len(bl):
            if bl[i].get('arc'):
                j=i
                while j+1<len(bl) and bl[j].get('arc') and bl[j].get('arcnext'): j+=1
                xa,xb=pos[i]+4,pos[j]+2*Q-4
                o.append(f'<path d="M{xa} {y0-18} Q{(xa+xb)/2} {y0-46} {xb} {y0-18}" fill="none" stroke="{P["red"]}" stroke-width="4"/>')
                i=j+1
            else: i+=1
    o.append('</g>'); o+=tx; o.append('</svg>'); open(salida,'w').write('\n'.join(o)); return tabla
def png(svgfile,pngfile):
    import re
    from playwright.sync_api import sync_playwright
    s=open(svgfile).read(); w,h=map(int,re.search(r'width="(\d+)" height="(\d+)"',s).groups())
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h}); pg.set_content('<body style="margin:0">'+s+'</body>'); pg.screenshot(path=pngfile); b.close()
