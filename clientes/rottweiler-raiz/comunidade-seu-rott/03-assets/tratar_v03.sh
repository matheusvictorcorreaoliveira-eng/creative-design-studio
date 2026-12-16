#!/bin/sh
# v03: cão de estúdio. Requer cao-v02.png (rodar tratar_v02.sh antes). Rodar dentro de 03-assets.
set -e
magick cao-v02.png -crop 800x760+280+940 +repage v3-base.png
# fiapos de grama junto às patas: tira do alfa os pixels esverdeados/claros da faixa inferior
magick v3-base.png -fx '(j>640 && g>r*0.84 && g>0.16) ? 0 : 1' -colorspace gray -morphology Open Disk:1 v3-grama.png
magick v3-base.png -alpha extract v3-grama.png -compose multiply -composite -morphology Erode Disk:0.8 -blur 0x0.55 v3-alfa.png
# resíduo amarelo-esverdeado entre os dedos: puxa para o tom da pata, sem mudar o contorno
magick v3-base.png -alpha off -channel G -fx '(j>612 && u.g>u.r*0.70) ? u.r*0.60 : u.g' +channel v3-cor1.png
magick v3-cor1.png -channel B -fx '(j>612 && u.b>u.r*0.42) ? u.r*0.34 : u.b' +channel v3-cor2.png
# baixa os brilhos estourados só na faixa das patas
magick v3-cor2.png \( +clone -evaluate multiply 0.68 \) \( v3-cor2.png -colorspace gray -level 38%,62% \( -size 800x760 xc:black -fill white -draw 'rectangle 0,652 800,760' -blur 0x8 \) -compose multiply -composite \) -compose over -composite v3-cor.png
# acabamento: contraste e textura do pelo, sem alterar forma
magick v3-cor.png -alpha off -sigmoidal-contrast 2.2x45% -unsharp 0x1.4+0.35+0.01 v3-rgb.png
# remove resíduo verde do cenário (o cão não tem verde)
magick v3-rgb.png -channel G -fx '(u.g>u.r*0.93) ? u.r*0.93 : u.g' +channel v3-rgb.png
magick v3-rgb.png v3-alfa.png -alpha off -compose CopyOpacity -composite -trim +repage cao-v03.png
rm v3-cor1.png v3-cor2.png v3-cor.png v3-base.png v3-grama.png v3-alfa.png v3-rgb.png
