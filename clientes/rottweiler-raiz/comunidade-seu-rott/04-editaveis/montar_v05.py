# v05 (estúdio refinado): python3 montar_v05.py NOME_STORIES NOME_FEED
import sys, pathlib
CW,CH=747,698
ICONES=['<path d="M3 8.5a2 2 0 0 1 2-2h2.2l1.6-2.3h6.4l1.6 2.3H19a2 2 0 0 1 2 2V18a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><circle cx="12" cy="13" r="3.6"/>',
 '<rect x="2.5" y="5" width="19" height="14" rx="2.5"/><circle cx="8.3" cy="10.4" r="2.2"/><path d="M5 16.2c.7-2 5.9-2 6.6 0M14.2 10h4.3M14.2 14h4.3"/>',
 '<path d="M12 3.2l2.7 5.5 6 .9-4.35 4.2 1.03 6-5.38-2.85-5.38 2.85 1.03-6L3.3 9.6l6-.9z"/>']
TEXTOS=['Envie uma foto ou vídeo do seu Rott.','Inclua o nome, a idade e seu @.','Os escolhidos saem nos Stories com crédito.']
def cena(h,cx,cy,k):
    chao=cy+668*k; luzx,luzy=640,cy+190*k
    def f(i,d): return f'<filter id="{i}" x="-100%" y="-200%" width="300%" height="500%"><feGaussianBlur stdDeviation="{d}"/></filter>'
    return f'''<svg class="cena" width="1080" height="{h}" viewBox="0 0 1080 {h}">
<defs>
<linearGradient id="parede" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3B1606"/><stop offset=".30" stop-color="#7E3210"/><stop offset=".56" stop-color="#A94C19"/><stop offset=".78" stop-color="#6E2B0C"/><stop offset="1" stop-color="#2C1004"/></linearGradient>
<radialGradient id="luz"><stop offset="0" stop-color="#FFC58A" stop-opacity=".92"/><stop offset=".30" stop-color="#F58E3F" stop-opacity=".62"/><stop offset=".62" stop-color="#D9651F" stop-opacity=".22"/><stop offset="1" stop-color="#D9651F" stop-opacity="0"/></radialGradient>
<radialGradient id="piso"><stop offset="0" stop-color="#FFB978" stop-opacity=".70"/><stop offset=".42" stop-color="#EF8636" stop-opacity=".48"/><stop offset="1" stop-color="#EF8636" stop-opacity="0"/></radialGradient>
<radialGradient id="vinheta" gradientUnits="userSpaceOnUse" cx="590" cy="{h*.48}" r="{h*.64}"><stop offset=".50" stop-color="#150500" stop-opacity="0"/><stop offset="1" stop-color="#150500" stop-opacity=".62"/></radialGradient>
{f("b14",14)}
<filter id="grao"><feTurbulence type="fractalNoise" baseFrequency=".78" numOctaves="2" seed="7"/><feColorMatrix type="saturate" values="0"/></filter></defs>
<rect width="1080" height="{h}" fill="url(#parede)"/>
<ellipse cx="{luzx}" cy="{luzy}" rx="640" ry="{600*k/.83}" fill="url(#luz)"/>
<image href="../03-assets/tela-v04.jpg" x="0" y="0" width="1080" height="1920" preserveAspectRatio="none" style="mix-blend-mode:soft-light" opacity=".20"/>
<ellipse cx="{cx+390*k}" cy="{chao-6}" rx="{640*k}" ry="{105*k}" fill="url(#piso)"/>
<ellipse cx="{cx+395*k}" cy="{chao-10}" rx="{255*k}" ry="{21*k}" fill="#3A1303" opacity=".46" filter="url(#b14)"/>
<rect width="1080" height="{h}" fill="url(#vinheta)"/>
<rect width="1080" height="{h}" filter="url(#grao)" opacity=".15" style="mix-blend-mode:soft-light"/></svg>'''
def peca(h,classe,p):
    k,cx,cy=p['k'],p['cx'],p['cao']
    li=''.join(f'<li{" class=destaque" if n==2 else ""} style="height:{p["linha"]}px"><div class="ic"><svg viewBox="0 0 24 24">{ICONES[n]}</svg></div><span>{t}</span></li>' for n,t in enumerate(TEXTOS))
    css=lambda topo,corpo: round(topo-.115*corpo)    # topo da maiúscula -> top do CSS
    base_seu=p['seu']+round(.708*p['cseu'])
    return f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="marca_v05.css">
<div class="peca {classe}" style="height:{h}px">
{cena(h,cx,cy,k)}
<div class="assin" style="top:{p['assin']}px" data-critico="assinatura"><b class="cond">Rottweiler Raiz</b><span>@rottweiler.raiz</span></div>
<h1 class="t cond seu" style="top:{css(p['seu'],p['cseu'])}px;font-size:{p['cseu']}px"><span data-critico="titulo-seu">Seu</span></h1>
<div class="chapeu" style="top:{base_seu-33}px" data-critico="chapeu"><i style="width:{p['fio']}px"></i><span class="cond">Comunidad<em>e</em></span></div>
<h1 class="t cond rott" style="top:{css(p['rott'],447)}px;font-size:447px"><span data-critico="titulo-rott">Rot<u>t</u></span></h1>
<img class="sombra" src="../03-assets/sombra-v05.png" style="left:{cx-300*k}px;top:{cy}px;width:{1100*k}px;height:{780*k}px">
<img class="cao" src="../03-assets/cao-v04.png" style="left:{cx}px;top:{cy}px;width:{CW*k}px;height:{CH*k}px">
<ul class="lista" style="top:{p['lista']}px;padding:{p['pad']}px 14px" data-critico="apoio">{li}</ul>
<div class="cta" style="top:{p['cta']}px;height:{p['hcta']}px" ><span class="cond" data-critico="cta">Mande por mensagem</span><b style="width:{p['hcta']-26}px;height:{p['hcta']-26}px"><svg viewBox="0 0 24 24"><path d="M21.5 3L10.8 13.7M21.5 3l-6.8 18-3.9-7.3L3.5 9.8z"/></svg></b></div>
</div></html>'''
ns,nf=sys.argv[1:3]
aqui=pathlib.Path(__file__).parent
aqui.joinpath(ns+'.html').write_text(peca(1920,'stories',dict(assin=262,seu=342,cseu=140,fio=250,rott=468,k=.815,cx=266,cao=648,lista=1252,linha=60,pad=18,cta=1500,hcta=104)))
aqui.joinpath(nf+'.html').write_text(peca(1350,'feed',dict(assin=64,seu=138,cseu=118,fio=290,rott=248,k=.69,cx=294,cao=436,lista=950,linha=57,pad=16,cta=1184,hcta=100)))
