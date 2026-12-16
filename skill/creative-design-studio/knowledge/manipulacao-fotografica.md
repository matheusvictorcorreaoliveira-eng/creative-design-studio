# Imagem: geração, composição e acabamento

## Geração por IA

Modelo, custo e decisão de gerar: `integrations/geracao-imagem.md`.

Prompt em blocos: **assunto e ação · ambiente · composição (formato, posição, espaço negativo) · câmera (ângulo, lente, foco) · luz · cor e materiais · acabamento · restrições (sem texto, sem logo, sem marca d'água)**. Evite adjetivos vazios ("ultra incrível 8K").

- Gere na proporção de uso, ou com margem para recorte; gere 1 candidato, avalie e corrija o prompt antes de pedir outro. Prefira editar a regenerar.
- Consistência: mesma referência de pessoa/produto/cenário, mesmo bloco de luz e cor; registre a geração (`integrations/geracao-imagem.md`).
- Produto real: **fotografe-se o real, gere-se o entorno.** Recorte o produto original e componha; se uma ferramenta recriar o produto, compare rótulo, proporção, cor e peças lado a lado, e descarte se divergir.
- Rosto real: não alterar traços, idade, corpo ou pele a ponto de mudar a pessoa; exige autorização de uso de imagem. Pessoa gerada nunca é apresentada como cliente, paciente ou equipe; resultado gerado nunca é apresentado como real.
- Upscale por último e conferido: modos criativos inventam textura e podem deformar rosto, letra e produto.

## Composição realista

1. **Perspectiva:** mesmo horizonte, altura de câmera e distorção de lente; verifique linhas de fuga e escala relativa.
2. **Luz:** uma direção principal, mesma dureza e temperatura. Corrija no elemento (dodge/burn, relight) antes de somar efeitos.
3. **Recorte:** borda conforme o material; cabelo e transparência com refino; sem halo (contraia 1 px ou descontamine a cor). Nitidez e desfoque de borda iguais aos da cena.
4. **Sombras:** em camadas: contato (curta, densa, junto ao apoio), projetada (direção da luz, esmaece e amacia com a distância), oclusão. Sombra colorida pelo ambiente, nunca preto puro uniforme.
5. **Reflexos e luz rebatida:** conforme a superfície; o ambiente tinge as bordas do objeto e o objeto afeta o entorno.
6. **Profundidade:** perspectiva atmosférica e desfoque graduado coerente com a distância.
7. **Unificação:** iguale pretos, brancos e contraste; depois um grading global discreto, protegendo cor de marca, produto e pele.
8. **Acabamento:** grão comum a todas as camadas, nitidez de saída moderada, textura com propósito. Retoque de pele preserva poros.

## Inspeção em 100%

- **Anatomia:** dedos, unhas, mãos em contato, dentes, olhos e catchlights, orelhas, articulações, cabelo fundindo no fundo.
- **Objetos:** geometria, simetria, rodas, talheres, cabos, telas, reflexos impossíveis, padrões que derretem, pseudo-texto.
- **Composto:** halo, flutuação, sombra em direção errada, escala, ruído desigual.

Defeito visível: corrija (retoque, máscara, outra imagem). Não esconda sob efeito.

## Edição não destrutiva

Originais e editáveis: `workflows/producao.md` (preservação). Máscaras, camadas de ajuste e objetos inteligentes; correções separadas por região, com nomes descritivos, sobre a foto original preservada. Compare com o original a cada ajuste; camada que piora sai. Sem Photoshop operável: use edição por IA, recorte dedicado e ImageMagick, e informe o que ficaria melhor com retoque manual.

## Máscaras e recortes

- Escolha a origem pela imagem: fundo liso permite máscara pela diferença do fundo; borda complexa pede ferramenta dedicada ou trabalho manual.
- Confira a máscara sozinha, em preto e branco, e por medida (área coberta): canal alfa, modo de cor ou opção persistente da ferramenta podem anular a operação sem erro.
- Julgue a borda na resolução final, sobre o fundo **novo**: contração e suavização na medida do material.

## Produto à frente da tipografia

Cria profundidade quando a palavra continua legível.

1. Planeje na composição quais letras o produto cobre e quanto; preserve o que identifica cada letra e valide no celular (de preferência com outra pessoa; sem isso, declare).
2. Camadas: fundo → texto e seus elementos → sombra do produto sobre eles → recorte do produto → informação que nada pode cobrir.
3. O recorte é cópia mascarada do produto já tratado, no mesmo lugar; texto segue vivo quando possível. Elemento gerado a partir do texto não acompanha edições: avise.
4. Quando ajudar a profundidade, sombra com a direção e a dureza da luz da cena, onde produto e letra se aproximam. Inspecione o encontro a 200%.

## Extensão de cenário

Para outro formato, prefira sobra já captada; depois extensão por ferramenta (se paga, `integrations/creditos.md`) ou reconstrução manual. Não amplie nem corte o produto só para preencher.

- Continue cor, gradiente e direção da luz, perspectiva, linha de apoio, desfoque e grão do original.
- Superfície simples: tom suave de baixa frequência mais grão contínuo. Espelhar vale só onde nada se repete de forma reconhecível; esticar faixas gera riscos e repetir blocos gera padrão.
- Transição em faixa, sem linha. Confira a 100% e com contraste exagerado (só para inspeção): emenda, riscos, ladrilho, diferença de textura. Declare o que ficou perceptível.
