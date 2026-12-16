# Tipografia

Fontes da marca vêm primeiro. Antes de usar outra: licença adequada, acentuação pt-BR completa (ã õ ç á ê), numerais e `R$` bem desenhados.

## Licença antes de usar

- Regra geral de ativos: `workflows/producao.md` (licença). Em fonte, confira na fundição ou no repositório oficial também o uso desktop e web.
- Instalar pede autorização. Guarde fonte e texto da licença juntos em `_marca/fontes/`, com origem e data; anote o nome PostScript para scripts.
- Fonte de sistema ou de assinatura: confira se o contrato cobre o uso e a entrega do editável. Sem confirmar, use só em estudo e declare.

## Escolha e combinação

- 1 ou 2 famílias; variedade vem de peso, largura e tamanho. Terceira só como assinatura pontual.
- Combine por **contraste claro com algo em comum** (proporção, época). Duas parecidas parecem engano.
- A voz decide: serifa de alto contraste (editorial, luxo), grotesca (tech, corporativo), condensada pesada (esporte, varejo), humanista/arredondada (acolhimento), mono (dado, detalhe técnico). São tendências, não regras: confronte com o clichê do nicho.
- Quando a escolha da fonte estiver em aberto (peça nova com decisão tipográfica; não em Econômico), **renderize 3 ou mais candidatas com o texto real**, no tamanho e no fundo de uso, e olhe lado a lado; registre por que a escolhida venceu. Com fonte da marca ou já aprovada, teste só ela com o texto real.
- Na ferramenta final, confira se a fonte está instalada e licenciada e se tem todos os caracteres usados (acentos, setas, símbolos): caractere ausente vira quadrado ou fonte substituta, mesmo sem erro no script.
- Amplie o título a 200% e procure pares que colidem, quase se tocam ou quebram o ritmo. Para abrir um par, prefira o ajuste de kerning; se a ferramenta não permitir, divida em camadas de texto vivas.
- Texto girado ou em curva é exceção: valide na prévia mobile.

## Escala para mobile (canvas 1080 px; a tela mostra ~36%)

| Papel | Feed | Stories |
|---|---|---|
| Título | 80–180 | 90–200 |
| Subtítulo | 40–60 | 44–68 |
| Corpo/apoio | ≥ 32 | ≥ 36 |
| Legal/condições | ≥ 22 | ≥ 24 |

Fontes finas, condensadas ou de olho pequeno pedem mais. Valide na prévia de 390 px de largura.

## Ajuste fino

- **Entrelinha:** display 0,9–1,1 (cuidado com acentos em caixa alta); subtítulo 1,15–1,25; corpo 1,3–1,45.
- **Tracking:** display grande −1% a −3%; corpo 0; caixa alta pequena +5% a +12%. Não espace minúsculas.
- **Kerning:** métrico + revisão óptica no título (AV, To, LT, números, "1", pontuação). Em HTML: `font-kerning:normal`; ajuste pares com `span`.
- **Linhas:** quebre por sentido; sem viúvas, artigo ou preposição no fim da linha; ≤ ~35 caracteres por linha em texto de apoio. `text-wrap:balance` ajuda, mas confira.
- Sem distorção horizontal/vertical, falso negrito ou falso itálico (`font-synthesis:none`).

## Linguagem editorial e publicitária

- **Editorial:** contraste de escala extremo, colunas, legendas pequenas, filetes, alinhamento rigoroso, tipo conversando com a imagem.
- **Publicitária:** título curto e dominante, bloco de apoio compacto, assinatura constante.
- **Preço:** número é o herói; `R$` e centavos menores, alinhados pela altura; "a partir de", parcelas e condições junto e legíveis. Use numerais tabulares em listas.

## Legibilidade sobre imagem

Nesta ordem: planejar área calma na foto → reposicionar → gradiente/escurecimento local invisível como efeito → bloco sólido com intenção gráfica. Contorno e sombra pesada são último recurso. `verificar.py contraste` mede cores sólidas (≥ 4,5:1 texto; ≥ 3:1 título grande); sobre foto, avalie no ponto mais claro e no mais escuro atrás das letras.
