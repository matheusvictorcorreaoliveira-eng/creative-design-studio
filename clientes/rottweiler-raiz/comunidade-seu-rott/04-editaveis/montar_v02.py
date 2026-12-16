# v02 (o Rott sai da foto): python3 montar_v02.py NOME_STORIES NOME_FEED
import sys, pathlib
SRC_TOPO=1045   # linha da foto (escala 1080x1920) que vira o topo da janela
def peca(h,classe,p):
    off=p['janela']-SRC_TOPO
    return f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="marca_v02.css">
<div class="peca {classe}" style="height:{h}px">
<div class="assin" style="top:{p['assin']}px" data-critico="assinatura"><b>Rottweiler Raiz</b><span>@rottweiler.raiz</span></div>
<div class="kicker" style="top:{p['kicker']}px" data-critico="chapeu"><i></i>COMUNIDADE</div>
<h1 class="titulo t" style="top:{p['titulo']}px;font-size:{p['corpo']}px" data-critico="titulo">Seu Rot<span class="par">t</span></h1>
<div class="janela" style="top:{p['janela']}px;height:{p['alt']}px"><img src="../03-assets/foto-v02.jpg" style="top:{-SRC_TOPO}px"></div>
<div class="recorte" style="height:{p['janela']+p['alt']}px"><img src="../03-assets/cao-v02.png" style="top:{off}px"></div>
<div class="apoio" style="top:{p['apoio']}px" data-critico="apoio"><p>Envie uma foto ou vídeo do seu Rott.</p><p>Inclua o nome, a idade e seu @.</p><p class="destaque">Os escolhidos saem nos Stories com crédito.</p></div>
<div class="cta" style="top:{p['cta']}px" data-critico="cta"><span>Mande por mensagem</span><svg viewBox="0 0 70 32" fill="none" stroke="#0D0B0A" stroke-width="5.5"><path d="M0 16H66M52 3l14 13-14 13"/></svg></div>
</div></html>'''
ns,nf=sys.argv[1:3]
aqui=pathlib.Path(__file__).parent
aqui.joinpath(ns+'.html').write_text(peca(1920,'stories',dict(assin=262,kicker=342,titulo=416,corpo=316,janela=662,alt=630,apoio=1314,cta=1492)))
aqui.joinpath(nf+'.html').write_text(peca(1350,'feed',dict(assin=74,kicker=122,titulo=168,corpo=270,janela=385,alt=630,apoio=1038,cta=1206)))
