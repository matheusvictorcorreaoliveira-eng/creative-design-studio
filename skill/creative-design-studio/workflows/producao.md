# Produção

Fluxo adaptável: em ajustes, execute só as etapas afetadas; as etapas 12–14 nunca são puladas.

| # | Etapa | Saída / critério para avançar |
|---|---|---|
| 1 | **Briefing** | Pedido interpretado: o que se sabe e o que falta. |
| 2 | **Cliente** | Sem nome de cliente, pergunte antes de criar pasta. `projeto.py marca` → `projeto.py novo` (ou a campanha existente) → registre o briefing em `01-briefing/briefing.md`. Sem perfil: `knowledge/identidade-visual.md`. Leia o perfil **antes** de propor. |
| 3 | **Objetivo** | Uma frase: quem deve fazer o quê, e por quê agora. Classifique: institucional, comercial ou performance. |
| 4 | **Referências** | `workflows/referencias.md`, na profundidade do modo. |
| 5 | **Conceito** | Ideia central em 1 frase + metáfora/cena visual + estilo justificado. Teste: se trocar o logo e servir a qualquer concorrente, refaça. |
| 6 | **Composição** | Esboço por formato: foco, ordem de leitura (1-2-3), grid, zonas de texto, respiro. Com elemento autoral, teste visualmente a parte de maior risco antes de fechar a rota. |
| 7 | **Recursos** | Lista: o que já existe, o que vem do cliente, banco, geração por IA (com custo), o que é vetor/código. Licença abaixo. |
| 8 | **Imagens** | Existente e real primeiro. Peça a imagem já com espaço negativo e luz previstos na composição. Salve em `03-assets/`. |
| 9 | **Montagem** | Texto, preço e logo na ferramenta de layout. Editável em `04-editaveis/`. |
| 10 | **Acabamento** | Integração, sombras, color grading unificado, textura, ajuste óptico. |
| 11 | **Stories** | Recomposição, não redimensionamento (abaixo). |
| 12 | **Render** | Arquivo final → `verificar.py previa` → **abra e olhe** a peça em tamanho real, a miniatura mobile e o overlay de zonas. |
| 13 | **QA** | `quality/checklist.md` (vistas e vetos) e `quality/avaliacao.md` (nota e comparação); `verificar.py pecas`. |
| 14 | **Correção** | Corrija e renderize de novo. Repita 12–14 até não restar veto. Após 3 ciclos sem chegar à meta, mude a composição ou o conceito, ou relate o limite. |
| 15 | **Exportação** | `06-exportacoes/feed` e `/stories`; previews em `05-previas`. Registre decisões em `briefing.md` (seção Registro). |

## Autonomia e aprovação

- Com informação suficiente, produza sem pedir permissão para cada etapa. Declare suposições criativas (não comerciais) no relato.
- Pare para confirmar apenas: dado comercial essencial ausente; consumo de créditos pagos ainda não autorizado (`integrations/creditos.md`); Premium (rota de conceito e quadro de estilo, salvo se o usuário dispensar); quadro de estilo quando houver elemento autoral de alto custo; primeira identidade proposta para cliente sem marca definida.

## Licença de ativos

Vale para fonte, foto, vetor, ícone, textura, mockup e saída de IA. Antes de baixar, instalar ou usar ativo novo, confira na origem oficial se a licença cobre o uso pretendido (comercial, anúncio, logotipo, incorporação, entrega do editável) e registre origem, licença e data; "grátis" não basta. Baixar pede autorização; download que consome créditos segue `integrations/creditos.md`. Ativo do cliente ou de peça já aprovada sem registro: anote a pendência e confirme.

## Quadro de estilo

Em Premium, elemento autoral ou peça-herói, antes do acabamento fino o esboço passa em dois testes: **posse** (com outro logo e produto, a ideia perde o sentido) e **integração** (texto, imagem e elemento têm relação intencional: escala, alinhamento, área calma planejada, sobreposição ou continuidade). Layout limpo, grid editorial ou texto em área reservada podem passar. Conferência técnica aprovada não significa direção boa.

Quando exigido, finalize primeiro a peça principal na área que decide a direção (conceito, elemento, tipografia, matéria, cor), com os textos reais. Mostre, diga o que ainda falta e os pontos fracos, e espere a aprovação antes de adaptar. Aprovar a direção não aprova as adaptações: cada formato é avaliado.

## Adaptação feed → stories

- Mesma narrativa, marca e hierarquia de mensagem; **composição própria**. Pergunte o que a proporção vertical permite contar (percurso, queda, sequência, escala, antes e depois) e reorganize elementos, enquadramento, tipografia e logo. Estender fundo é recurso, não a solução.
- Mantenha o que faz a campanha ser reconhecida, inclusive o achado principal da peça; empilhar o mesmo bloco mais abaixo não basta. Avalie os formatos lado a lado: cada um deve parecer o original.
- A mesma fotografia pode servir a vários formatos: mude hierarquia, escala e quebra do texto, posição de assinatura e CTA; preserve o que funcionou. Sem sobra suficiente: `knowledge/manipulacao-fotografica.md` (extensão de cenário). Se a foto não permitir composição própria, diga e proponha nova captura ou geração orçada.
- Proibido: barras ou blur preenchendo sobra, esticar, cortar rosto ou produto, só centralizar o feed num canvas maior.
- Informação crítica dentro da zona segura; fundo e atmosfera podem sangrar até as bordas.

## Rota local de composição (sem ferramenta externa)

Use quando for a melhor solução (limites em `integrations/ferramentas.md`), não por ser a mais fácil. HTML/CSS ou SVG renderizado por `renderizar.mjs`:

- canvas no tamanho exato do formato (`html,body{margin:0}`; contêiner com largura e altura fixas);
- fontes via `@font-face` apontando para arquivos em `_marca/fontes/` ou `03-assets/` (caminhos relativos);
- marque texto essencial, preço, CTA e logo com `data-critico="nome"`: o renderizador acusa o que sair da zona segura ou estourar a caixa;
- um HTML por formato (`..._feed_v01.html`, `..._stories_v01.html`) com CSS de marca compartilhado.

## Preservação de originais e editáveis

- Original recebido ou gerado não se edita: trabalhe em cópia. Em campanha com várias rodadas, registre soma de verificação (`shasum -a 256`) dos originais e das versões aprovadas e confira no fim.
- Cada rodada cria arquivos novos; versão anterior e aprovada ficam como estão.
- Mestre com camadas e texto vivo; fontes, máscaras, assets e comando de reconstrução ao lado, em `04-editaveis/`. Declare o que está achatado, em imagem ou só se edita por código, e onde estão os ajustes originais.
- Ao aprovar: confira se os finais em `06-exportacoes/` são os aprovados e têm editável de mesmo nome (se preciso, copie sem renomear o anterior) e registre no índice de aprovados.

## Nomes e versões

`cliente_campanha_formato[_variacao]_vNN.ext` (minúsculas, hífen dentro de cada parte). Ex.: `casa-brasa_inverno_stories_hook-b_v02.png`. Carrossel: variação `c01`, `c02`. Chame `projeto.py arquivo` **uma única vez** por formato/variação em cada versão, **antes** de salvar o editável; use o mesmo nome no editável e na exportação, trocando a extensão. Uma nova chamada depois de salvar o editável devolve a versão seguinte. Feed e stories podem ter versões diferentes quando só um é revisado. Nunca sobrescreva versão entregue nem arquivo original do cliente.
