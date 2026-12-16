#!/bin/sh
# reconstrói foto-tratada.jpg a partir do original (rodar dentro de 03-assets)
set -e
magick originais/foto-limpa_900x1600.webp -filter Lanczos -resize 1080x1920! -unsharp 0x0.8+0.55+0.008 base.png
# cão: luz e calor locais
magick base.png \( +clone -modulate 100,104 -gamma 1.16 -channel R -evaluate multiply 1.025 -channel B -evaluate multiply 0.97 +channel \) \
  \( -size 1080x1920 xc:black -fill white -draw "ellipse 720,1310 330,380 0,360" -blur 0x110 \) -composite step1.png
# fundo do topo: um pouco mais frio e fundo para o texto
magick step1.png \( +clone -modulate 92,92 -channel B -evaluate multiply 1.04 +channel \) \
  \( -size 1080x1920 gradient:white-black -level 45%,100% \) -composite -quality 95 foto-tratada.jpg
rm base.png step1.png
