# Ferramentas

## Descobrir antes de usar

Conexões mudam. Na primeira necessidade da sessão: `verificar.py ambiente` (local) e busca nas ferramentas/MCPs disponíveis (ToolSearch) só pelo que a demanda exige. Não presuma nomes, saldo nem recursos; não invente ferramenta. Chamadas de status e simulação de custo são gratuitas; não teste conexão gerando conteúdo.

## Escolha pelo que a arte exige

Primeiro defina o resultado (matéria, foto, vetor, tipografia, quantidade, quem vai editar); depois o meio. Escolha pela qualidade necessária, fidelidade, editabilidade, custo e o que já está disponível; com empate, fique com a rota mais barata e reversível. Modelo de imagem e gasto: `integrations/geracao-imagem.md`. A ferramenta mais fácil não é critério. Combine quando cada uma fizer uma parte melhor (ex.: elemento gerado por código, composto em camadas no Photoshop, vetor mestre no Illustrator, sistema no Figma) e não use ferramenta que não acrescente.

## Escolha por tarefa

| Tarefa | Preferência | Alternativa |
|---|---|---|
| Foto, cenário, modelo, textura, expandir, relight, recorte, upscale | Magnific | gerador de imagem de outro conector disponível; banco licenciado; foto do cliente |
| Retoque e composto complexos, PSD | Photoshop (se operável) | edição Magnific + ImageMagick; indicar acabamento manual pendente |
| Layout, tipografia, grid, componentes, editável | Figma | HTML/SVG local + `renderizar.mjs` |
| Template editável pelo cliente, produção em escala | Canva | Figma com componentes; designs do Magnific |
| Vetor, padrões, máscaras | SVG à mão ou Illustrator (se operável) | rsvg-convert |
| Voz e SFX (só peça audiovisual) | ElevenLabs | áudio do Magnific |
| Elemento que nenhuma ferramenta entrega (generativo, geométrico, simulação, séries por dados) | código local (Node, SVG, canvas) | construção manual no Photoshop ou Illustrator |
| Pesquisa visual | navegador integrado / busca web | Playwright; referências do usuário |
| Anúncios de referência | conector Meta Ads (library search) | biblioteca pública no navegador |

**Editável em camadas primeiro.** HTML/SVG serve bem a peça tipográfica ou geométrica, série gerada por dados e protótipo. Não entrega camadas a um designer, não retoca foto, não faz CMYK nem sangria, e não substitui composição fotográfica.

## Programação

Código é meio de arte quando o elemento pede. Guarde em `04-editaveis/<versao>-fonte/` com o comando para reproduzir; exporte elemento, sombra, luz e textura em camadas separadas e mantenha textos como texto vivo na ferramenta de layout. Informe o que só se edita pelo código. Sem instalar dependência sem autorização. Script de um projeto não entra na skill nem define estética de outro.

## Magnific

1. `magnific_start` (capacidades e regras) e `account_balance`.
2. Antes de operação paga, estime com `simulate_cost` e siga `integrations/creditos.md`. Saldo baixo: priorize assets existentes.
3. Aguarde com a ferramenta de espera; **não reenvie** geração lenta. Inspecione o resultado antes de usar.
4. Para controle manual dos prompts: `knowledge/manipulacao-fotografica.md`.

## Figma

Siga as instruções do próprio conector: carregue a skill de uso do Figma antes de escrever no arquivo e crie a sessão quando exigido. Um frame por formato (nomes iguais aos arquivos), auto layout, estilos/variáveis da marca, camadas nomeadas, logo vetorial importado. Confira por screenshot e exporte; salve link do arquivo em `04-editaveis/figma.md`. Não altere arquivos do cliente sem pedido: crie arquivo ou página própria. Por script, um vetor criado pode ser reposicionado para a origem do traçado: ajuste a posição e confira a imagem. Nem toda opção de efeito é aceita pela API; confira o resultado.

## Canva

Use o MCP do Canva se conectado (kit de marca, templates, exportação). Se pedir autenticação, diga ao usuário para autorizar via `/mcp` e ofereça a alternativa. Link editável em `04-editaveis/canva.md`.

## Photoshop

Verifique nesta ordem: (1) ponte de apps locais do Magnific (`plugin_status`; depois catálogo e chamada); (2) script ExtendScript via `osascript` com o app instalado (pode pedir permissão de automação do macOS, que é do usuário); (3) controle de tela, só se o usuário aceitar. Sem nenhuma, use a alternativa e diga o que falta. Instalação do app não significa que é operável.

Script no Photoshop ou Illustrator:
- antes, veja se há documentos abertos; opere e feche **só o documento que o script criou**; nunca encerre o app com documento do usuário;
- salve o `.jsx` em UTF-8 **com BOM** (sem ele o Photoshop pode corromper acentos); em heredoc do shell, sequências `\u` podem ser convertidas;
- suprima diálogos e restaure as preferências; reabra o arquivo salvo e confira camadas;
- retorno "ok" não prova resultado: olhe a imagem (acentos, caracteres ausentes, posição).

Cuidados: PNG com paleta abre em cor indexada e a duplicação falha (converta para RGBA); colar numa máscara ou canal pede uma camada comum ativa. Já validado por script: camadas e grupos, texto editável, mesclagem, estilos de camada, máscara a partir de imagem, camadas de ajuste (curvas, matiz e saturação), cópia mesclada recortada, objeto inteligente, importação de PNG em camadas, PSD e PNG; no Illustrator, traçados, texto, `.ai`, SVG e PNG. Não validados: selecionar assunto, recorte de cabelo, retoque, recursos generativos, vetorização de imagem.

## ElevenLabs

Só para áudio em peça animada. Consulte uso/saldo antes; liste vozes em vez de inventar IDs; não repita geração como retry. Clonagem de voz exige autorização da pessoa.

## Dados e instalações

Upload de material do cliente para um serviço: só o necessário à tarefa. Credenciais ficam nos conectores. Instalar dependência ou conector: explique a necessidade e peça autorização.
