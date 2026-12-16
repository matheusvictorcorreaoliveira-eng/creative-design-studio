# Geração de imagem: escolha de modelo e custo

Use antes de gerar ou editar por IA, comparar modelos ou pedir gasto. Prompt e acabamento: `knowledge/manipulacao-fotografica.md`. Modelos e preços mudam: a skill guarda o método; os números são os da consulta do dia.

## 1. Precisa gerar?

Primeiro, o que a direção pede. Vetor, tipografia, composição e código são caminhos próprios, sem foto. **Se a direção pede foto**, avalie nesta ordem: ativo do cliente → foto real (feita para o projeto ou licenciada; banco pode custar créditos) → retoque ou composição do que existe → edição por IA localizada → geração nova.

## 2. Escolher a rota

1. **Exigências:** fidelidade a produto ou pessoa reais, imagens de referência, edição localizada, proporção, pixels úteis, quantidade, uso comercial pretendido.
2. **Portão:** rota que não atende uma exigência está fora, mesmo mais barata. Confira nos termos do serviço o uso comercial das saídas; sem confirmar, diga.
3. **Levante todas as rotas já disponíveis** (cada conector pago com saldo, ferramentas locais) antes de propor recarga, assinatura ou instalação.
4. **Ordem do dinheiro**, entre rotas que atendem igualmente: crédito já pago que expira sem acumular → crédito já pago que acumula (diga o que deixa de sobrar, se o saldo for dividido com outro uso) → pagamento por uso já configurado → compra ou contratação. Toda rota paga segue `integrations/creditos.md`.
5. **Custo efetivo:** preço × tentativas prováveis + retoque, não o preço de uma imagem.

Rascunho pode usar rota barata. Na peça-herói, prefira o modelo que foi melhor num teste **daquela categoria**; sem teste que compense, escolha pelas exigências, diga que é uma aposta e avalie a primeira saída. Ranking geral só sugere candidatos.

## 3. Estimar antes de gastar

- Estime com a **configuração de produção** (modelo, resolução, proporção, qualidade, quantidade, referências). A configuração padrão da ferramenta pode custar bem menos e enganar.
- O que apresentar, autorização e orçamento: `integrations/creditos.md`.
- Estimativa gratuita pode criar projeto ou bloco na conta: avise.
- Depois de gerar, confira os **pixels** entregues, não o rótulo de resolução.

## 4. Comparar modelos (quando não há vencedor na categoria e o custo se paga)

- Mesmo briefing e prompt, proporção o mais próxima possível, uma saída por modelo.
- Defina antes os critérios (obediência ao briefing, matéria, luz, defeitos de IA, relações entre partes da cena, resolução útil).
- Avaliação cega: renomeie as saídas e remova metadados; quando valer, use avaliador sem contexto. Proporção ou estilo podem revelar a origem: registre.
- Amplie a 200%. Uma amostra por modelo é indício; diferença pequena não é conclusiva. Nenhum aprovado: pare e reveja o briefing ou a rota.
- Teste de referência (fidelidade, consistência, edição) é outro teste: não deduza do primeiro.

**Placar local:** `placar-modelos.md`, na pasta do arquivo de aprendizados gerais que `projeto.py marca` informar (sem ele, na raiz dos clientes, `projeto.py raiz`). Uma linha por teste: data, categoria, modelo e onde rodou, configuração, nota, estimado, cobrado, pixels, limites. Consulte antes de escolher; resultado antigo pede reconferência. Sem dado de cliente.

## 5. Vale outra geração?

Antes de pedir, responda:

1. Qual defeito ou lacuna ela resolve, e ele aparece no tamanho de uso?
2. Retoque, recorte, composição, enquadramento ou **direção de arte** resolvem sem gerar? Peça que parece fraca pode ter problema de composição, não de imagem.
3. Qual a chance de resolver sem estragar o que está bom? Edição por IA pode alterar outras áreas: leve ao composto só a região corrigida.
4. Custo em relação ao saldo e ao valor da peça; o que acontece se falhar.

Apresente a recomendação, inclusive "não gerar". Recusado ou fracassado: siga com a base atual e declare o limite.

## Registro

`03-assets/geracao.md`: modelo, onde rodou, configuração, prompt, referências, custo estimado e cobrado, arquivo gerado, aprovado ou descartado e por quê.
