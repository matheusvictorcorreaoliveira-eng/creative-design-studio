# Live "Seu filhote chegou": python3 montar.py NOME_STORIES NOME_FEED
import sys, pathlib
PW,PH=900,700   # pessoa.png (recorte; corta na direita e embaixo -> sangrar)
YT='<svg viewBox="0 0 24 24" width="{s}" height="{s}"><rect x="1.5" y="5" width="21" height="14" rx="4.5" fill="#F0944A"/><path d="M10 9.2v5.6l4.8-2.8z" fill="#1A0802"/></svg>'
PATA='<svg viewBox="0 0 24 24" width="{s}" height="{s}"><circle cx="6.5" cy="9.5" r="2.1"/><circle cx="10" cy="6" r="2.1"/><circle cx="14" cy="6" r="2.1"/><circle cx="17.5" cy="9.5" r="2.1"/><path d="M12 11.5c-3 0-6 3.4-6 5.9 0 1.7 1.4 2.4 3 2.1 1.3-.3 2-.7 3-.7s1.7.4 3 .7c1.6.3 3-.4 3-2.1 0-2.5-3-5.9-6-5.9z"/></svg>'
def cena(h,lx,ly,r):
    return f'''<svg class="cena" width="1080" height="{h}" viewBox="0 0 1080 {h}">
<defs><linearGradient id="base" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A0F04"/><stop offset=".5" stop-color="#40180A"/><stop offset="1" stop-color="#1A0802"/></linearGradient>
<radialGradient id="luz"><stop offset="0" stop-color="#FFB46E" stop-opacity=".95"/><stop offset=".28" stop-color="#E0782E" stop-opacity=".70"/><stop offset=".6" stop-color="#9E4614" stop-opacity=".30"/><stop offset="1" stop-color="#9E4614" stop-opacity="0"/></radialGradient>
<radialGradient id="vinheta" gradientUnits="userSpaceOnUse" cx="540" cy="{h*.45}" r="{h*.7}"><stop offset=".55" stop-color="#0E0400" stop-opacity="0"/><stop offset="1" stop-color="#0E0400" stop-opacity=".7"/></radialGradient>
<filter id="grao"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="5"/><feColorMatrix type="saturate" values="0"/></filter></defs>
<rect width="1080" height="{h}" fill="url(#base)"/>
<circle cx="{lx}" cy="{ly}" r="{r}" fill="url(#luz)"/>
<image href="../03-assets/tela.jpg" x="0" y="0" width="1080" height="1920" preserveAspectRatio="none" style="mix-blend-mode:soft-light" opacity=".55"/>
<circle cx="{lx}" cy="{ly}" r="{r*.46}" fill="none" stroke="#FFB46E" stroke-opacity=".22" stroke-width="2"/>
<circle cx="{lx}" cy="{ly}" r="{r*.62}" fill="none" stroke="#FFB46E" stroke-opacity=".10" stroke-width="2"/>
<rect width="1080" height="{h}" fill="url(#vinheta)"/>
<rect width="1080" height="{h}" filter="url(#grao)" opacity=".14" style="mix-blend-mode:soft-light"/></svg>'''
def peca(h,cls,p):
    s=p['esc']; pw,ph=PW*s,PH*s; px=1080-pw+p.get('dx',0); py=p['py'] if 'py' in p else h-ph
    hx=px+680*s; hy=py+150*s          # centro aproximado da cabeça
    return f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="marca.css">
<div class="peca {cls}" style="height:{h}px">
{cena(h,hx,hy,p['luz'])}
<div class="assin" style="top:{p['assin']}px" data-critico="assinatura"><b class="cond">Rottweiler Raiz</b><span>@rottweiler.raiz</span></div>
<div class="pill cond" style="top:{p['pill']}px" data-critico="selo"><i></i><span>Live gratuit<u>a</u></span></div>
<h1 class="titulo cond" style="top:{p['tit']}px" data-critico="titulo"><span style="font-size:{p['t1']}px">Seu <em>filhote</em></span><span style="font-size:{p['t2']}px">chegou. E agora?</span></h1>
<p class="sub" style="top:{p['sub']}px;font-size:{p['fsub']}px" data-critico="subtitulo">Manejo certo na chegada ao novo lar</p>
<img class="pessoa" src="../03-assets/pessoa.png" style="left:{px}px;top:{py}px;width:{pw}px;height:{ph}px">
<div class="data" style="top:{p['data']}px" data-critico="data"><span class="dia cond" style="font-size:{p['fdia']}px"><span>Terça-feira</span></span><span class="num cond" style="font-size:{p['fnum']}px;margin:{p['gap']}px 0">22/12</span><span class="hora" style="font-size:{p['fhora']}px">{YT.format(s=p['fhora']+14)}<span><b>20H</b> · ao vivo no YouTube</span></span></div>
<div class="nome" style="left:{p['nx']}px;top:{p['ny']}px" data-critico="nome"><small>Com</small><strong style="font-size:{p['fnome']}px">Marcelo Miranda</strong></div>
<div class="aviso" style="top:{p['av']}px;height:{p['hav']}px;padding:0 {p['pav']}px;{'right:auto;width:%dpx;box-sizing:border-box' % p['avw'] if p.get('avw') else ''}" data-critico="aviso"><div class="ic" style="width:{p['ic']}px;height:{p['ic']}px">{PATA.format(s=round(p['ic']*.6)).replace('<svg ','<svg style="fill:#2A0F03;stroke:none" ')}</div><p><b style="font-size:{p['fav1']}px">Não é só para Rottweiler.</b><span style="font-size:{p['fav2']}px">Tem outra raça ou gosta de cães? Participe.</span></p></div>
</div></html>'''
ns,nf=sys.argv[1:3]; aqui=pathlib.Path(__file__).parent
aqui.joinpath(ns+'.html').write_text(peca(1920,'stories',dict(esc=1.5,dx=40,py=978,luz=600,assin=262,pill=344,tit=432,t1=181,t2=117,sub=744,fsub=40,
  av=856,hav=112,pav=26,ic=62,fav1=38,fav2=29,
  data=1024,fdia=30,fnum=186,gap=10,fhora=34,nx=72,ny=1350,fnome=54)))
aqui.joinpath(nf+'.html').write_text(peca(1350,'feed',dict(esc=1.27,dx=60,py=540,luz=470,assin=64,pill=140,tit=224,t1=164,t2=106,sub=476,fsub=34,
  data=606,fdia=26,fnum=150,gap=8,fhora=29,nx=72,ny=900,fnome=46,
  av=1066,hav=190,pav=24,ic=56,fav1=34,fav2=27,avw=430)))
