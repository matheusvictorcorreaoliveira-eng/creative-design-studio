# Briefing: Comunidade Seu Rott (Rottweiler Raiz)

Preencha o que se sabe; apague linhas irrelevantes. ★ = nunca supor.

- Data do pedido:
- Peça(s) e formatos: (padrão: feed + stories)
- Modo:
- Objetivo (quem faz o quê):
- Tipo: institucional | comercial | performance
- Público:
- Mensagem principal:
- Textos obrigatórios (grafia exata) ★:
- Oferta / preço / condições / validade ★:
- Datas, horários, local, contato ★:
- Serviço/procedimento e responsável técnico/registro, se o setor exigir ★:
- CTA e destino:
- Materiais recebidos:
- Obrigatório / proibido:
- Prazo e orçamento de créditos autorizado, se houver (`integrations/creditos.md`):

## Pendências

## Registro (decisões, ferramentas, créditos gastos, aprovações)

## Registro — 30/11/2026
- Pedido: "recria essa arte usando as habilidades da skill profissional". Modo Profissional.
- Textos mantidos como na arte enviada. Acréscimo: ficha "Nome • Idade • Seu @" (só rótulos).
- Objetivo: dono de Rottweiler mandar foto ou vídeo por mensagem.
- Conceito: o foco da câmera no rosto do Rott + ficha de crédito, a partir do gesto da pessoa que filma na foto.
- Foto: a limpa enviada (900x1600), tratada localmente e ampliada 1,2x. Origem e licença não informadas (pendência).
- Descartado: folhas do galho na frente do título (a 200% parecia sujeira).
- Reconstrução: 03-assets/tratar_foto.sh; 04-editaveis/montar.py + marca.css. Textos vivos em HTML; foto e tratamento achatados no JPG.
- Créditos: nenhum. Peça ainda não aprovada.

## Rodada 2 — 30/11/2026 (v02)
- v01 aprovada; pedido: outra versão diferente. v01 preservada (arquivos próprios intactos).
- Conceito: o Rott sai da própria foto e passa na frente do título, em pôster claro (creme).
- Reconstrução: 03-assets/tratar_v02.sh (usa recorte/mascara.png, Vision local) e 04-editaveis/montar_v02.py + marca_v02.css.
- Cor nova só para texto pequeno sobre creme: #98480F (caramelo escurecido, proposta).
- Créditos: nenhum. v02 ainda não aprovada.

## Rodada 3 — 30/11/2026 (v03)
- v02 sem resposta de aprovação; pedido: "totalmente diferente, mais profissional, de designer sênior".
- Conceito: pôster de campanha em estúdio. Rott isolado em fundo caramelo contínuo, à frente de "ROTT" em escala máxima; uma grade (72–1008) para cabeçalho, título, passos e chamada.
- Instruções numeradas 1–3 (mesmo texto); a 3 é o resultado.
- Imagem: cão recortado da foto limpa (Vision, local), resíduo de grama e verde corrigido, contraste do pelo; fundo e sombras construídos em SVG.
- Reconstrução: tratar_v02.sh → tratar_v03.sh; montar_v03.py + marca_v03.css.
- Aviso do renderizador "titulo fora da zona (esquerda)": caixa inclui a margem lateral da letra; tinta do R dentro, conferido no overlay.
- Referências: Behance/Dribbble (miniaturas): "Rise Through Layers" (grade de microtexto), outdoor Habitat (contenção). Buscas renderam pouco.
- Créditos: nenhum. v03 ainda não aprovada.

## Rodada 4 — 30/11/2026 (v04, ajuste sobre a v03)
- Pedido: melhorar sombra das patas; engrossar a fonte de "Seu Rott"; fundo com iluminação, sem chapado; checklist e botão mais bonitos.
- Fonte: testadas DIN Condensed Bold, Avenir Next Condensed Heavy, Helvetica Neue Condensed Black e Impact; escolhida a Avenir Next Condensed Heavy (desvio da DIN aprovada nos vídeos, a pedido). Fonte do macOS: licença para entrega do editável não conferida.
- Fundo: tela pintada gerada por ruído com semente fixa, luz principal do alto à direita, facho, halo, piso iluminado, vinheta e grão.
- Sombra: contato a partir do contorno das patas + oclusão + projeção + oclusão do corpo. Luz de recorte quente no cão.
- Checklist: painel escuro com ícones (câmera, ficha, estrela) no lugar da numeração; terceiro item destacado. CTA: pílula creme com ícone de enviar.
- Reconstrução: tratar_v02.sh → v03 → v04; montar_v04.py + marca_v04.css. v03 preservada. Créditos: nenhum. v04 não aprovada.

## Rodada 5 — 30/11/2026 (v05)
- Pedido: respiro em cima e embaixo no checklist; CTA um pouco mais baixa e melhor; sombra mais profissional; repaginação geral. (v04 sem aprovação registrada.)
- Sombra: projetada a partir do alfa real (cada perna presa na pata, penumbra crescente) + corpo achatado + contato (tratar_v05.sh).
- Fundo: sem manchas aparentes; ciclorama em degradê, luz atrás do cão, piso iluminado, textura leve. Facho removido.
- "Comunidade": sem pílula; fio + texto na base de "Seu". Título com degradê creme e sombra; cão projeta sombra sobre as letras.
- Checklist: respiro interno, destaque recuado, ícones circulares. CTA: botão caramelo, mesmo raio do painel.
- Stories: botão termina em 1604 px (26 px abaixo da v04); o texto do CTA fica dentro da zona segura, a base do botão passa 24 px. Primeira tentativa (1628) cortava o texto na zona e foi descartada. Não testado no aparelho.
- Créditos: nenhum. v05 não aprovada.

## Rodada 6 — 30/11/2026 (v06)
- v05 reprovada: preferiu a v04 (vibe; etiqueta "Comunidade" com ponto e contorno).
- v06 = v04 + respiro no checklist, CTA mais baixa (mesmo desenho creme) e sombra por silhueta (sombra-v05.png).
- Stories: botão termina em 1596 px; texto dentro da zona segura, base do botão 16 px além. Não testado no aparelho.
- Reconstrução: montar_v06.py + marca_v06.css. Créditos: nenhum. v06 não aprovada.
