# Campanhas, séries e formatos especiais

## Campanha

1. Conceito-mãe + frase de campanha.
2. **Sistema** antes das peças: constantes (assinatura gráfica, tratamento de foto, grade, tipografia, posição de logo) e variáveis (mensagem, imagem, cor de acento).
3. Produza o key visual, valide-o, só então desdobre. Teste: três peças lado a lado parecem a mesma campanha sem serem a mesma arte?
4. Entregue o plano de peças (objetivo, mensagem, formato) e registre a campanha no histórico do perfil.

| Tipo | Arco típico | Atenção |
|---|---|---|
| Lançamento | teaser → revelação → prova/detalhe → chamada | não revelar antes da hora |
| Inauguração | anúncio → contagem → dia → agradecimento | data, horário, endereço confirmados |
| Vendas / promocional | oferta → benefício → urgência real → último dia | condições e validade legíveis; urgência só se verdadeira |
| Sazonal | ligar a estação a uma necessidade do público | fugir do enfeite genérico |
| Data comemorativa | o que a marca tem de legítimo a dizer sobre a data | confirmar data do ano; evitar ícones óbvios; em datas sensíveis, tom sóbrio e sem venda oportunista |
| Institucional | uma ideia, prova concreta, respiro | sem linguagem de oferta |
| Identidade de campanha | assinatura, paleta derivada, módulos, regras de uso | deriva da marca, não a substitui |

## Carrossel (padrão 1080×1350; stories só se pedido ou como peça de divulgação)

- Roteiro antes do layout: capa com hook → 1 ideia por card → síntese → CTA. Use a menor quantidade que conta a história.
- Capa funciona sozinha e promete algo específico que os cards cumprem.
- Continuidade: grade fixa, elemento que atravessa o corte, indicador de avanço discreto. Varie o layout interno sem quebrar o sistema.
- Panorama contínuo: componha em largura `1080×N` e fatie com `magick painel.png -crop 1080x1350 +repage card_%02d.png`; nada essencial a menos de 60 px das emendas.
- Revise todos em sequência, lado a lado (`magick montage`).

## Banners e capas

Confirme plataforma e dimensão atuais na fonte oficial (mudam). Considere recortes responsivos e sobreposição de avatar ou botões; mantenha o essencial no centro seguro.

## Peças animadas (só quando solicitado)

1. Aprove primeiro o frame final estático (key frame).
2. Roteiro de movimento: 0–2 s hook, desenvolvimento, assinatura/CTA com tempo de leitura. Um movimento principal por vez; easing coerente com a marca. Preveja leitura sem som.
3. Texto, preço e logo animados em camadas controladas (HyperFrames ou Remotion; skills já instaladas). Vídeo generativo só para elementos fotográficos; custo conforme `integrations/creditos.md`.
4. Voz, SFX ou trilha apenas se o pedido exigir (ver integrações). Confira licença da trilha, sobretudo em anúncio.
5. Revise por quadros extraídos e pelo vídeo final. Edição de vídeo gravado, legendas e retenção: skill `video-editor`.
