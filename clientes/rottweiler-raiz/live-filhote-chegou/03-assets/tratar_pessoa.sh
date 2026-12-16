#!/bin/sh
# recorte do convidado (Vision local, recorte.swift da campanha comunidade-seu-rott) + luz de recorte quente à direita.
# Rosto e corpo não são alterados; só borda de luz e leve contraste global. Rodar dentro de 03-assets.
set -e
magick pessoa_mascara.png -colorspace gray -morphology Erode Disk:2.4 -blur 0x1.1 p-a.png
magick pessoa_area.png -sigmoidal-contrast 1.6x50% -modulate 100,103 p-rgb.png
# borda de luz no lado direito/alto (luz vinda de cima à direita)
magick p-a.png \( p-a.png -virtual-pixel black -distort Affine '0,0 -6,5' \) -compose minus_src -composite -blur 0x2.5 p-a.png -compose multiply -composite p-rim.png
magick -size 900x700 xc:'#FFB46A' p-rim.png -alpha off -compose CopyOpacity -composite -channel A -evaluate multiply 0.6 +channel p-rimcor.png
magick p-rgb.png p-rimcor.png -compose screen -composite p-t.png
magick p-t.png p-a.png -alpha off -compose CopyOpacity -composite pessoa.png
rm p-*.png
