#!/bin/sh
# v05: sombra no piso construída a partir da silhueta real (luz do alto, à frente e à direita:
# a sombra cai para trás e à esquerda). Requer cao-v04.png e patas-sombra-v04.png. Rodar em 03-assets.
set -e
OX=300; CW=1100; CH=780
magick cao-v04.png -alpha extract v5-a.png
magick -size ${CW}x${CH} xc:black v5-acc.png
# --- 1) sombra de cada perna, presa na própria pata: x0 largura y0 base ---
for leg in "100 135 470 680" "245 145 455 654" "505 100 505 692" "603 105 500 675"; do
  set -- $leg
  X0=$(($1+OX)); B=$4
  magick -size ${CW}x${CH} xc:black \( v5-a.png -crop ${2}x$((B-$3+8))+$1+$3 +repage \) -geometry +$X0+$3 -compose over -composite \
    -virtual-pixel black -distort Affine "$X0,$B $X0,$B  $((X0+100)),$B $((X0+100)),$B  $X0,$((B-200)) $((X0-200)),$((B-34))" v5-leg.png
  # penumbra cresce e a densidade cai conforme se afasta da pata
  magick v5-leg.png -blur 0x2.2 v5-perto.png
  magick v5-leg.png -blur 0x11 v5-longe.png
  magick -size 300x${CH} gradient:white-black -rotate 90 -resize 230x${CH}! v5-g.png
  magick -size ${CW}x${CH} xc:white v5-g.png -geometry +$((X0+$2/2-230))+0 -composite \
    \( -size ${CW}x${CH} xc:black -fill white -draw "rectangle $((X0+$2/2)),0 $CW,$CH" -blur 0x2 \) -compose lighten -composite v5-dist.png
  # v5-dist: branco = perto da pata, preto = longe
  magick v5-longe.png v5-perto.png v5-dist.png -compose over -composite \( v5-dist.png -level -45%,100% \) -compose multiply -composite v5-leg2.png
  magick v5-acc.png \( v5-leg2.png -evaluate multiply 0.84 \) -compose screen -composite v5-acc.png
done
# --- 2) sombra do corpo: silhueta inteira achatada no piso, bem difusa ---
magick -size ${CW}x${CH} xc:black v5-a.png -geometry +$OX+0 -compose over -composite -virtual-pixel black \
  -distort Affine "$OX,672 $OX,668  $((OX+700)),672 $((OX+700)),668  $OX,72 $((OX-230)),612" -blur 0x17 -evaluate multiply 0.56 v5-corpo.png
magick v5-acc.png v5-corpo.png -compose screen -composite v5-acc.png
# --- 3) contato sob as patas ---
magick -size ${CW}x${CH} xc:black \( patas-sombra-v04.png -alpha extract \) -geometry +$OX+0 -compose over -composite -evaluate multiply 0.95 v5-contato.png
magick v5-acc.png v5-contato.png -compose screen -composite v5-acc.png
magick -size ${CW}x${CH} xc:'#1B0701' v5-acc.png -alpha off -compose CopyOpacity -composite sombra-v05.png
rm v5-*.png
