#!/bin/sh
# v02: gera foto-v02.jpg e cao-v02.png (rodar dentro de 03-assets; usa recorte/mascara.png, feita com recorte/recorte.swift)
set -e
magick originais/foto-limpa_900x1600.webp -filter Lanczos -resize 1080x1920! -unsharp 0x0.8+0.55+0.008 base.png
magick base.png \( +clone -modulate 100,104 -gamma 1.16 -channel R -evaluate multiply 1.025 -channel B -evaluate multiply 0.97 +channel \) \
  \( -size 1080x1920 xc:black -fill white -draw "ellipse 720,1310 330,380 0,360" -blur 0x110 \) -composite -gamma 1.07 -quality 95 foto-v02.jpg
magick -size 1080x1920 xc:black \( recorte/mascara.png -colorspace gray -morphology Erode Disk:1.2 -blur 0x0.6 \) -geometry +280+940 -compose over -composite mascara-cheia.png
magick foto-v02.jpg mascara-cheia.png -alpha off -compose CopyOpacity -composite cao-v02.png
rm base.png mascara-cheia.png
