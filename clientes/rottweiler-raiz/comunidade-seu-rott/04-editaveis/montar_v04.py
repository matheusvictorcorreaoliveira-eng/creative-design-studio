# v04 (estúdio com luz): python3 montar_v04.py NOME_STORIES NOME_FEED
import sys, pathlib
CW,CH=747,698
PATAS=[(137,676,46),(319,651,40),(559,688,50),(657,671,46)]   # x, base, raio (px do recorte)
ICONES=['<path d="M3 8.5a2 2 0 0 1 2-2h2.2l1.6-2.3h6.4l1.6 2.3H19a2 2 0 0 1 2 2V18a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><circle cx="12" cy="13" r="3.6"/>',
 '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><circle cx="8.3" cy="10.4" r="2.2"/><path d="M5 16.2c.7-2 5.9-2 6.6 0M14.2 10h4.3M14.2 14h4.3"/>',
 '<path d="M12 3.2l2.7 5.5 6 .9-4.35 4.2 1.03 6-5.38-2.85-5.38 2.85 1.03-6L3.3 9.6l6-.9z"/>']
TEXTOS=['Envie uma foto ou vídeo do seu Rott.','Inclua o nome, a idade e seu @.','Os escolhidos saem nos Stories com crédito.']
def cena(h,cx,cy,k):
    chao=cy+668*k; meio=cy+300*k
    s=f'<polygon points="{cx+95*k},{cy+668*k} {cx+319*k},{cy+643*k} {cx+668*k},{cy+664*k} {cx+575*k},{cy+692*k}" fill="#240B01" opacity=".50" filter="url(#b26)"/>'
    for x,y,r in PATAS:
        X,Y=cx+x*k,cy+y*k
        # sombra projetada para a esquerda (luz do alto à direita) + oclusão sob a pata
        s+=f'<ellipse cx="{X-52*k}" cy="{Y+1}" rx="{r*2.5*k}" ry="{10*k}" transform="rotate(2.5 {X} {Y})" fill="#220A01" opacity=".52" filter="url(#b8)"/>'
        s+=f'<ellipse cx="{X}" cy="{Y+1}" rx="{r*1.18*k}" ry="{9.5*k}" fill="#190701" opacity=".66" filter="url(#b4)"/>'
    def f(i,d): return f'<filter id="{i}" x="-100%" y="-300%" width="300%" height="700%"><feGaussianBlur stdDeviation="{d}"/></filter>'
    return f'''<svg class="cena" width="1080" height="{h}" viewBox="0 0 1080 {h}">
<defs><radialGradient id="base" gradientUnits="userSpaceOnUse" cx="650" cy="{meio}" r="{h*.60}">
<stop offset="0" stop-color="#D9742F"/><stop offset=".30" stop-color="#B7561D"/><stop offset=".62" stop-color="#853510"/><stop offset="1" stop-color="#3A1504"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#FFC182" stop-opacity=".56"/><stop offset=".55" stop-color="#FF9A4C" stop-opacity=".20"/><stop offset="1" stop-color="#FF9A4C" stop-opacity="0"/></radialGradient>
<radialGradient id="piso"><stop offset="0" stop-color="#FFB87A" stop-opacity=".60"/><stop offset=".55" stop-color="#F58C3E" stop-opacity=".26"/><stop offset="1" stop-color="#F58C3E" stop-opacity="0"/></radialGradient>
<linearGradient id="facho" gradientUnits="userSpaceOnUse" x1="1080" y1="0" x2="430" y2="{chao}"><stop offset="0" stop-color="#FFE2BD" stop-opacity=".24"/><stop offset=".65" stop-color="#FFD09A" stop-opacity=".09"/><stop offset="1" stop-color="#FFD09A" stop-opacity="0"/></linearGradient>
<radialGradient id="vinheta" gradientUnits="userSpaceOnUse" cx="560" cy="{h*.47}" r="{h*.66}"><stop offset=".52" stop-color="#1A0700" stop-opacity="0"/><stop offset="1" stop-color="#1A0700" stop-opacity=".66"/></radialGradient>
{f("b4",4)}{f("b8",8)}{f("b26",24)}{f("b60",46)}
<filter id="grao"><feTurbulence type="fractalNoise" baseFrequency=".82" numOctaves="2" seed="7"/><feColorMatrix type="saturate" values="0"/></filter></defs>
<rect width="1080" height="{h}" fill="url(#base)"/>
<image href="../03-assets/tela-v04.jpg" x="0" y="0" width="1080" height="1920" preserveAspectRatio="none" style="mix-blend-mode:soft-light" opacity=".56"/>
<g style="mix-blend-mode:screen"><polygon points="860,-80 1190,40 {cx+640*k},{chao+30} {cx+70*k},{chao+10}" fill="url(#facho)" filter="url(#b60)"/>
<ellipse cx="640" cy="{meio}" rx="{520*k/.84}" ry="{470*k/.84}" fill="url(#halo)"/></g>
<ellipse cx="{cx+400*k}" cy="{chao+2}" rx="{600*k}" ry="{112*k}" fill="url(#piso)" style="mix-blend-mode:screen"/>
{s}
<rect width="1080" height="{h}" fill="url(#vinheta)"/>
<rect width="1080" height="{h}" filter="url(#grao)" opacity=".13" style="mix-blend-mode:soft-light"/></svg>'''
def peca(h,classe,p):
    k,cx,cy=p['k'],p['cx'],p['cao']
    li=''.join(f'<li{" class=destaque" if n==2 else ""} style="height:{p["linha"]}px"><div class="ic"><svg viewBox="0 0 24 24">{ICONES[n]}</svg></div><span>{t}</span></li>' for n,t in enumerate(TEXTOS))
    css=lambda topo_caixa,corpo: round(topo_caixa-.115*corpo)   # converte topo da maiúscula em top do CSS
    return f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="marca_v04.css">
<div class="peca {classe}" style="height:{h}px">
{cena(h,cx,cy,k)}
<div class="assin" style="top:{p['assin']}px" data-critico="assinatura"><b>Rottweiler Raiz</b><span>@rottweiler.raiz</span></div>
<h1 class="t seu" style="top:{css(p['seu'],p['cseu'])}px;font-size:{p['cseu']}px"><span data-critico="titulo-seu">Seu</span></h1>
<div class="chapeu" style="top:{p['chapeu']}px" data-critico="chapeu"><i></i><span>Comunidad<u>e</u></span></div>
<h1 class="t rott" style="top:{css(p['rott'],p['crott'])}px;font-size:{p['crott']}px"><span data-critico="titulo-rott">Rot<span class="par">t</span></span></h1>
<img class="sombra" src="../03-assets/patas-sombra-v04.png" style="left:{cx}px;top:{cy}px;width:{CW*k}px;height:{(CH+40)*k}px;opacity:.9">
<img class="cao" src="../03-assets/cao-v04.png" style="left:{cx}px;top:{cy}px;width:{CW*k}px;height:{CH*k}px">
<ul class="lista" style="top:{p['lista']}px" data-critico="apoio">{li}</ul>
<div class="cta" style="top:{p['cta']}px;height:{p['hcta']}px" data-critico="cta"><span>Mande por mensagem</span><b style="width:{p['hcta']-22}px;height:{p['hcta']-22}px"><svg viewBox="0 0 24 24"><path d="M21.5 3L10.8 13.7M21.5 3l-6.8 18-3.9-7.3L3.5 9.8z"/></svg></b></div>
</div></html>'''
ns,nf=sys.argv[1:3]
aqui=pathlib.Path(__file__).parent
aqui.joinpath(ns+'.html').write_text(peca(1920,'stories',dict(assin=262,seu=342,cseu=140,chapeu=382,rott=468,crott=447,k=.83,cx=250,cao=660,lista=1274,linha=63,cta=1486,hcta=92)))
aqui.joinpath(nf+'.html').write_text(peca(1350,'feed',dict(assin=64,seu=138,cseu=118,chapeu=162,rott=248,crott=447,k=.715,cx=276,cao=456,lista=968,linha=62,cta=1172,hcta=88)))
