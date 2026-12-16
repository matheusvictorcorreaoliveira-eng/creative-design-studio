# v03 (pôster de estúdio): python3 montar_v03.py NOME_STORIES NOME_FEED
import sys, pathlib
CW,CH=747,698                                   # cao-v03.png
PATAS=[(137,675,46),(319,650,40),(559,687,50),(657,670,46)]   # x, base, raio (px do recorte)
def cena(h,cx,cy,k,luz):
    chao=cy+672*k
    s=''
    for x,y,r in PATAS:
        X,Y=cx+x*k,cy+y*k
        s+=f'<ellipse cx="{X+14*k}" cy="{Y-3}" rx="{r*1.9*k}" ry="{11*k}" fill="#2A0E02" opacity=".42" filter="url(#b9)"/>'
        s+=f'<ellipse cx="{X+4*k}" cy="{Y-4}" rx="{r*.95*k}" ry="{5.5*k}" fill="#170701" opacity=".78" filter="url(#b3)"/>'
    return f'''<svg class="cena" width="1080" height="{h}" viewBox="0 0 1080 {h}">
<defs><radialGradient id="luz" gradientUnits="userSpaceOnUse" cx="600" cy="{luz}" r="{h*.62}">
<stop offset="0" stop-color="#CB6E2E"/><stop offset=".45" stop-color="#C4692A"/><stop offset="1" stop-color="#B66023"/></radialGradient>
<filter id="b3" x="-60%" y="-300%" width="220%" height="700%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="b9" x="-60%" y="-300%" width="220%" height="700%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="b30" x="-60%" y="-300%" width="220%" height="700%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="grao"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7"/><feColorMatrix type="saturate" values="0"/></filter></defs>
<rect width="1080" height="{h}" fill="url(#luz)"/>
<ellipse cx="{cx+450*k}" cy="{chao+4}" rx="{390*k}" ry="{30*k}" fill="#4A1B04" opacity=".38" filter="url(#b30)"/>
{s}
<rect width="1080" height="{h}" filter="url(#grao)" opacity=".16" style="mix-blend-mode:soft-light"/></svg>'''
def peca(h,classe,p):
    k,cx,cy=p['k'],p['cx'],p['cao']
    itens=['Envie uma foto ou vídeo do seu Rott.','Inclua o nome, a idade e seu @.','Os escolhidos saem nos Stories com crédito.']
    li=''.join(f'<li{" class=destaque" if n==2 else ""} style="height:{p["linha"]}px"><i>{n+1}</i><span>{t}</span></li>' for n,t in enumerate(itens))
    return f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="marca_v03.css">
<div class="peca {classe}" style="height:{h}px">
{cena(h,cx,cy,k,cy+120)}
<div class="assin" style="top:{p['assin']}px" data-critico="assinatura"><b>Rottweiler Raiz</b><span>@rottweiler.raiz</span></div>
<div class="lockup" style="top:{p['seu']}px;left:{p['le']}px;width:{1008-p['le']}px" data-critico="chapeu"><span class="t seu" style="font-size:{p['cseu']}px">Seu</span><span class="chapeu" style="margin-top:{round(p['cseu']*.724)-30}px">Comunidad<u>e</u></span></div>
<h1 class="rott t" style="top:{p['rott']}px;font-size:{p['crott']}px" ><span data-critico="titulo">Rot<span class="par">t</span></span></h1>
<img class="cao" src="../03-assets/cao-v03.png" style="left:{cx}px;top:{cy}px;width:{CW*k}px;height:{CH*k}px">
<ol class="passos" style="top:{p['passos']}px" data-critico="apoio">{li}</ol>
<div class="cta" style="top:{p['cta']}px;height:{p['hcta']}px" data-critico="cta"><span>Mande por mensagem</span><svg viewBox="0 0 70 32" fill="none" stroke="#E0843F" stroke-width="5.5"><path d="M0 16H66M52 3l14 13-14 13"/></svg></div>
</div></html>'''
ns,nf=sys.argv[1:3]
aqui=pathlib.Path(__file__).parent
aqui.joinpath(ns+'.html').write_text(peca(1920,'stories',dict(assin=260,seu=340,cseu=164,le=68,rott=480,crott=618,k=.83,cx=250,cao=740,passos=1328,linha=50,cta=1500,hcta=78)))
aqui.joinpath(nf+'.html').write_text(peca(1350,'feed',dict(assin=72,seu=146,cseu=114,le=70,rott=244,crott=618,k=.70,cx=270,cao=512,passos=1012,linha=49,cta=1178,hcta=78)))
