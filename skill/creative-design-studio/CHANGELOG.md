# Changelog

## 1.3.0 (2026-12-16)

- Seção "Chamada pela Web Design Studio": produção de assets de site dentro do projeto web, sem formatos sociais nem rubrica de peça; regra de créditos inalterada.

## 1.2.1 (2026-11-27)

Regra de gasto alterada por decisão do usuário e centralizada.

- Novo `integrations/creditos.md`, única regra de gasto: todo consumo pago exige autorização prévia, sem limiar de valor ou de saldo; sete itens antes de pedir; orçamento por projeto ou campanha com execução sem confirmação individual dentro do limite; gratuito, consulta, estimativa e ferramenta local são autônomos.
- Removidos o limiar percentual e a expressão "gasto relevante"; os demais módulos apenas apontam para a regra.
- Autoteste acusa regra de gasto fora do módulo central.

## 1.2.0 (2026-11-27)

Consolidação dos dois projetos de laboratório (segmentos diferentes). Entram métodos gerais; nenhuma estética, produto, preço ou ranking de modelo faz parte da skill.

- Módulo `integrations/geracao-imagem.md` (sob demanda): precisa gerar, escolha de rota, estimativa com a configuração real, teste comparativo, placar local fora da skill, decisão sobre nova geração e registro.
- Módulo `knowledge/fotografia-produto.md` (sob demanda): verdade do produto, direção por material, alimentos, defeitos de IA, relações entre partes e tratamento por material.
- Imagem: correção por região comparada ao original; máscaras; produto à frente da tipografia; extensão de cenário.
- Elementos autorais: derivar do próprio produto; equilíbrio entre criatividade e sofisticação; quando reduzir ou remover.
- Produção: testes de posse e integração antes do acabamento; mesma foto em vários formatos; preservação de originais e editáveis.
- Pesquisa específica do nicho; verificação de licença antes de baixar ou instalar fontes; dois vetos (ativo sem licença; produto apresentado como real sem confirmação) e revisão de protagonismo.
- Photoshop por script: operações e cuidados observados.
- Revisão independente antes do commit: sem achado crítico. Ajustados: testes de posse e integração limitados a Premium e peça-herói; limiar de confirmação de gasto em um só lugar; geração sem ordem que force foto; escolha de modelo sem teste obrigatório; veto de imagem sem barrar ficção identificada; licença para qualquer ativo; regras de luz, alimento e efeito como ponto de partida, não receita; cosméticos no roteamento de setor regulado.

### Evidência e limites
Dois projetos fictícios aprovados pelo usuário (8,5/10 cada). Vários métodos vêm de um único caso. Não validados: foto ou produto de cliente real, recorte de cabelo ou transparência, retoque manual, edição generativa localizada, seguimento de referência por modelo, extensão por ferramenta generativa, logotipo final, impresso, resultado em veiculação.

## 1.1.0 (2026-11-26)

Aprendizados do primeiro projeto de laboratório. Generalizam o processo; nenhuma estética do projeto faz parte da skill.

- Módulo `knowledge/elementos-autorais.md` (sob demanda): elemento próprio a partir do conceito, cara de template, construir e abandonar, matéria e luz, integração.
- Quadro de estilo antes das adaptações; stories com composição própria; comparação entre versões e referências; revisor independente como diagnóstico.
- Teste de tipos com o texto real; caracteres ausentes e pares a 200%; vistas obrigatórias e contraste nos pixels.
- Escolha de ferramentas pela necessidade artística; uso de código; notas de Photoshop, Illustrator e Figma.
- Alcance das devolutivas (ajuste, cliente, direção do usuário, ofício) e arquivo de aprendizados gerais fora da skill.
- Correções: renderizador avisa fonte indisponível e imagem ampliada; nomes derivados de pastas fora do padrão; conflito de cotas de referências; ajuste parte da versão aprovada; roteamento de key visual e lançamento; A/B e Econômico sem ambiguidade; `contraste --em`.

### Limites conhecidos
Sem cobertura de impresso (CMYK, sangria) nem método de redação de títulos. Recorte, retoque e vetorização por script não validados. A detecção de fonte compara medidas e pode não acusar uma fonte cujas medidas coincidam com as da substituta; também não acusa caracteres fora do `unicode-range` de uma fonte declarada, nem imagem usada dentro de `<pattern>` do SVG. O aviso de ampliação é indício: confira a 200%.

## 1.0.1 (2026-11-26)

Correções da validação prática.

- Setor regulado: as regras de compliance passam a ser lidas em qualquer peça, orgânica ou paga, com ou sem oferta, inclusive em ajuste pontual.
- `verificar.py pecas` confere também a raiz e outras subpastas de exportação; corte extra sem medida de referência é erro (`--tamanho formato=LxA`, ou formato nomeado `LxA`).
- `projeto.py arquivo` considera os editáveis ao escolher a versão e mostra o nome do editável. Chamar uma vez por peça e versão.
- Financiamento e crédito: bloqueio explícito de exportação sem os dados; parcelamento de varejo sem juros tem lista própria; novo veto no checklist.

## 1.0.0 (2026-11-26)

Versão inicial.

- Núcleo com regras invioláveis, quatro modos e roteamento sob demanda.
- Workflows: produção, referências, campanhas/formatos especiais, performance.
- Conhecimento: composição, tipografia, direção de arte e estilos, imagem, identidade de marca, performance.
- Checklist com vetos e rubrica 0–100.
- Scripts sem dependências extras: projetos com isolamento, render HTML/SVG, verificação técnica, autoteste.

### Não testado nesta versão
Produção de arte real; geração no Magnific; escrita no Figma; Canva; automação do Photoshop; áudio no ElevenLabs.
