#!/bin/sh
# v04: fundo de estúdio, luz de recorte no cão e sombra de contato. Requer cao-v03.png. Rodar dentro de 03-assets.
set -e
W=747; H=698
# --- cão com luz de recorte quente (vinda do alto à direita) ---
magick cao-v03.png -alpha extract v4-a.png
magick v4-a.png \( v4-a.png -virtual-pixel black -distort Affine '0,0 -5,4' \) -compose minus_src -composite -blur 0x2.2 v4-a.png -compose multiply -composite v4-rim.png
magick -size ${W}x${H} xc:'#FFB36B' v4-rim.png -alpha off -compose CopyOpacity -composite -channel A -evaluate multiply 0.55 +channel v4-rimcor.png
magick cao-v03.png \( v4-rimcor.png \) -compose screen -composite v4-t.png
magick v4-t.png v4-a.png -alpha off -compose CopyOpacity -composite cao-v04.png
# --- sombra de contato desenhada a partir do contorno de cada pata (x y_base raio) ---
magick -size ${W}x$((H+40)) xc:black v4-m.png
for p in "137 675 46" "319 650 40" "559 687 50" "657 670 46"; do
  set -- $p
  magick v4-a.png -crop $((2*$3+10))x24+$(($1-$3-5))+$(($2-12)) +repage -threshold 35% v4-pata.png
  magick v4-m.png v4-pata.png -geometry +$(($1-$3-5))+$(($2-12+5)) -compose lighten -composite v4-m.png
done
magick v4-m.png -blur 0x3.6 v4-m.png
magick -size ${W}x$((H+40)) xc:'#140601' v4-m.png -alpha off -compose CopyOpacity -composite patas-sombra-v04.png
# --- fundo: tela pintada de estúdio (manchas suaves em várias escalas, semente fixa) ---
magick -seed 41 -size 18x32 xc:gray50 +noise Random -colorspace gray -resize 1080x1920! -blur 0x28 -auto-level v4-g1.png
magick -seed 7 -size 54x96 xc:gray50 +noise Random -colorspace gray -resize 1080x1920! -blur 0x9 -auto-level v4-g2.png
magick v4-g1.png v4-g2.png -define compose:args=86,14 -compose blend -composite -blur 0x7 -level 2%,98% -quality 93 tela-v04.jpg
rm v4-*.png
