# gera os HTMLs de stories e feed: python3 montar.py NOME_STORIES NOME_FEED
import sys, pathlib
def foco(x0,y0,x1,y1,h,lx,ly):
    L=54
    d=f"M{x0},{y0+L}V{y0}H{x0+L} M{x1-L},{y0}H{x1}V{y0+L} M{x1},{y1-L}V{y1}H{x1-L} M{x0+L},{y1}H{x0}V{y1-L}"
    linha=f"M{x0},{ly}H{lx}"
    return f'''<svg class="camada" height="{h}" viewBox="0 0 1080 {h}" fill="none" stroke="#E0843F" style="filter:drop-shadow(0 1px 3px rgba(0,0,0,.55))">
<path d="{d}" stroke-width="7"/><path d="{linha}" stroke-width="3"/><circle cx="{x0}" cy="{ly}" r="7" fill="#E0843F" stroke="none"/></svg>'''
def peca(h,foto_y,pos,foco_args,ficha_xy,veu,classe):
    fx,fy=ficha_xy
    return f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="marca.css">
<div class="peca {classe}" style="height:{h}px">
<img class="foto" src="../03-assets/foto-tratada.jpg" style="top:{foto_y}px">
<div style="inset:0;background:{veu}"></div>
<div class="assin" style="top:{pos['assin']}px" data-critico="assinatura"><b>Rottweiler Raiz</b><span>@rottweiler.raiz</span></div>
<div class="kicker" style="top:{pos['kicker']}px" data-critico="chapeu"><i></i>COMUNIDADE</div>
<h1 class="titulo t" style="top:{pos['titulo']}px;font-size:{pos['corpo']}px" data-critico="titulo">Seu Rot<span class="par">t</span></h1>
<div class="apoio" style="top:{pos['apoio']}px" data-critico="apoio"><p>Envie uma foto ou vídeo do seu Rott.</p><p>Inclua o nome, a idade e seu @.</p><p class="destaque">Os escolhidos saem nos Stories com crédito.</p></div>
<div class="cta" style="top:{pos['cta']}px" data-critico="cta"><span>Mande por mensagem</span><svg viewBox="0 0 46 32" fill="none" stroke="#0D0B0A" stroke-width="5.5"><path d="M0 16H42M28 3l14 13-14 13"/></svg></div>
{foco(*foco_args)}
<div class="ficha" style="left:{fx}px;top:{fy}px" data-critico="ficha"><span>Nome</span><em>•</em><span>Idade</span><em>•</em><span>Seu @</span></div>
</div></html>'''
ns,nf=sys.argv[1:3]
aqui=pathlib.Path(__file__).parent
# stories 1080x1920
aqui.joinpath(ns+'.html').write_text(peca(1920,0,
 dict(assin=266,kicker=346,titulo=416,corpo=316,apoio=716,cta=930),
 (776,958,1030,1212,1920,741,1150),(338,1119),
 'radial-gradient(ellipse 640px 190px at 560px 770px,rgba(13,11,10,.42),rgba(13,11,10,0) 100%),linear-gradient(180deg,rgba(13,11,10,.42) 0,rgba(13,11,10,.14) 40%,rgba(13,11,10,0) 55%)','stories'))
# feed 1080x1350 (recorte próprio da foto: y 360–1710; assinatura em uma linha à esquerda)
aqui.joinpath(nf+'.html').write_text(peca(1350,-360,
 dict(assin=76,kicker=142,titulo=198,corpo=252,apoio=405,cta=582),
 (776,598,1030,852,1350,741,790),(338,759),
 'linear-gradient(180deg,rgba(13,11,10,.60) 0,rgba(13,11,10,.40) 40%,rgba(13,11,10,0) 56%)','feed'))
