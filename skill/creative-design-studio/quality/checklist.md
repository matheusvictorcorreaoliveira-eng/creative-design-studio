# Checklist de entrega

Pré-condição, sobre o arquivo final de **cada** formato e repetida após a última correção:

1. tamanho real;
2. celular (prévia de 390 px) e, em 4:5 ou 9:16, overlay de zonas;
3. **200% nas áreas críticas** (`magick peca.png -crop LxA+X+Y +repage -resize 200% recorte.png`): rostos, mãos, produto, logo, textos pequenos, pares do título e, em elemento construído ou composto, encontros, cruzamentos, bordas, sombras e pontas;
4. contraste do texto: em fundo chapado, pelas cores; sobre foto, degradê, luz ou textura, nos pixels ao lado das letras (`verificar.py contraste ... --em`, que informa o pior ponto da área).

## Vetos (qualquer um bloqueia a entrega)

- [ ] Preço, data, nome, condição, contato ou procedimento errado, inventado ou com marcador `[...]`. Compare **caractere por caractere** com o briefing.
- [ ] Caractere ausente (quadrado) ou fonte substituída sem decisão.
- [ ] Erro de ortografia, acentuação ou gramática. Releia todo texto visível, inclusive em embalagens, telas e cenário.
- [ ] Logo recriado, distorcido, recolorido sem autorização ou versão errada.
- [ ] Rosto, produto ou embalagem fornecidos alterados.
- [ ] Anatomia ou objeto com defeito visível; pseudo-texto.
- [ ] Ativo ou identidade de outro cliente.
- [ ] Essencial fora da zona segura, cortado, sobreposto ou ilegível no celular.
- [ ] Dimensão ou arquivo errado.
- [ ] Parcela, financiamento ou crédito sem todos os dados que `workflows/performance.md` exige para o caso.
- [ ] Violação conhecida de regra do setor ou da plataforma; ativo que a licença não permite usar assim, ou ativo novo sem licença conferida (`workflows/producao.md`).
- [ ] Imagem gerada ou composta apresentada como registro real, ou peça que atribui a produto ou serviço real porção, característica ou resultado não confirmado. Ficção, conceito ou ilustração identificados e não enganosos não contam.

## Revisão

**Mensagem:** objetivo claro em 2 s · fiel ao briefing · ordem de leitura como planejada · CTA coerente com o tipo de peça.
**Composição:** foco único · alinhamentos · margens e espaçamentos consistentes · equilíbrio e respiro · sem tangências · stories recomposto de fato.
**Tipografia:** hierarquia · quebras de linha · kerning do título · tamanho mínimo · contraste no pior ponto.
**Marca:** cores, fontes, tom e fotografia conforme o perfil · restrições e correções anteriores respeitadas.
**Imagem:** resolução sem serrilhado ou ampliação visível · luz, sombra, perspectiva e escala coerentes · recortes limpos · produto realista.
**Protagonismo:** vista pequena ou desfocada mostra primeiro o que o briefing quer; elemento e efeito não competem com ele.
**Originalidade:** não replica referência nem solução de outro projeto · não serviria a qualquer concorrente · não parece template (`knowledge/elementos-autorais.md`).

## Sinais de IA e de template (corrigir)

Pele plástica, brilho e HDR uniformes · composição central simétrica sem motivo · bokeh e partículas decorativas · neon, hologramas ou gradiente roxo-azul sem relação com a marca · ícones genéricos e formas flutuando · várias fontes · todo texto em pílulas ou cartões · sombras e efeitos em tudo · cenário rico que não diz nada · detalhes que derretem de perto.

## Antes de fechar

- [ ] `verificar.py pecas` sem erros e avisos do renderizador resolvidos ou justificados
- [ ] Editável salvo (ou limitação informada) e nomes corretos
- [ ] Carrossel revisado em sequência; campanha revisada lado a lado
