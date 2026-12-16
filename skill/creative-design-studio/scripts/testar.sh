#!/usr/bin/env bash
# Autoteste da skill: estrutura, caminhos e scripts. Não usa serviços externos.
set -u
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
S="$SKILL/scripts"
T="$(mktemp -d "${TMPDIR:-/tmp}/cds-teste.XXXXXX")"
trap 'rm -rf "$T"' EXIT
export CDS_RAIZ="$T/raiz" PYTHONDONTWRITEBYTECODE=1
falhas=0
espera() { # codigo descricao comando...
  local esperado=$1 desc=$2; shift 2
  "$@" >"$T/log" 2>&1; local obtido=$?
  if [ "$obtido" = "$esperado" ]; then echo "ok    $desc"; else echo "FALHA $desc (saída $obtido, esperado $esperado)"; sed 's/^/      /' "$T/log"; falhas=$((falhas+1)); fi
}
contem() { grep -q -- "$1" "$T/log" && echo "ok      ↳ $1" || { echo "FALHA   ↳ ausente: $1"; falhas=$((falhas+1)); }; }

# estrutura e frontmatter
espera 0 "frontmatter e caminhos citados" python3 - "$SKILL" <<'PY'
import re, sys
from pathlib import Path
s = Path(sys.argv[1]); t = (s / "SKILL.md").read_text()
m = re.match(r"---\n(.*?)\n---\n", t, re.S); assert m, "frontmatter ausente"
campos = dict(l.split(": ", 1) for l in m.group(1).splitlines())
assert campos["name"] == s.name == "creative-design-studio"
assert 0 < len(campos["description"]) <= 1536, "description"
assert ": " not in campos["description"], "YAML: ': ' em valor sem aspas"
assert len(t.splitlines()) <= 150, "SKILL.md grande"
ruins = []
for md in s.rglob("*.md"):
    if md.name in ("CHANGELOG.md", "README.md"): continue
    for ref in re.findall(r"`((?:workflows|knowledge|integrations|templates|quality|scripts)/[\w.-]+)`", md.read_text()):
        if not (s / ref).is_file(): ruins.append((md.name, ref))
assert not ruins, ruins
modulos = [p for d in ("workflows","knowledge","integrations","templates","quality") for p in (s/d).glob("*.md")]
todo = "".join(p.read_text() for p in s.rglob("*.md") if p.name not in ("README.md","CHANGELOG.md")) + (s/"scripts/projeto.py").read_text()
orfaos = [p.name for p in modulos if p.name not in todo]
assert not orfaos, "módulos sem referência: %s" % orfaos
linhas = {}
for p in modulos + [s/"SKILL.md"]:
    for l in set(p.read_text().splitlines()):
        if len(l) > 70: linhas.setdefault(l, []).append(p.name)
dup = {l: f for l, f in linhas.items() if len(f) > 1}
assert not dup, "linhas duplicadas: %s" % dup
PY

# projetos e isolamento
espera 0 "cria campanha" python3 "$S/projeto.py" novo --cliente "Clínica Teste" --campanha "Verão"
C="$CDS_RAIZ/clinica-teste/verao"
espera 0 "estrutura completa" test -d "$C/06-exportacoes/stories" -a -d "$C/03-assets/originais" -a -f "$C/01-briefing/briefing.md"
echo "editado" > "$CDS_RAIZ/clinica-teste/_marca/perfil.md"
espera 0 "repetir não sobrescreve" python3 "$S/projeto.py" novo --cliente "Clínica Teste" --campanha "Verão"
espera 0 "perfil preservado" grep -qx editado "$CDS_RAIZ/clinica-teste/_marca/perfil.md"
espera 1 "bloqueia cliente quase homônimo" python3 "$S/projeto.py" novo --cliente "ClinicaTeste" --campanha x
espera 0 "marca avisa nome parecido" python3 "$S/projeto.py" marca "Clinica Test"; contem "parecidos"
espera 0 "outro cliente isolado" python3 "$S/projeto.py" novo --cliente "Oficina Zeta" --campanha "Revisão"
espera 1 "raiz em disco ausente falha" env CDS_RAIZ="$T/nao/existe/raiz" python3 "$S/projeto.py" listar
espera 0 "nome de exportação v01" python3 "$S/projeto.py" arquivo --pasta "$C" --formato feed; contem "clinica-teste_verao_feed_v01.png"

# render e verificação (páginas técnicas, não são peças)
pagina() { cat > "$1" <<HTML
<!doctype html><meta charset="utf-8"><style>html,body{margin:0}main{position:relative;width:1080px;height:$2px;background:#123}
p{position:absolute;left:100px;top:$3px;margin:0;font:48px sans-serif;color:#fff}</style><main><p data-critico="titulo">Teste técnico ção</p>$4</main>
HTML
}
pagina "$T/feed.html" 1350 600 ""
pagina "$T/stories.html" 1920 900 ""
pagina "$T/ruim.html" 1920 40 '<img src="inexistente.png">'
printf '%s' '<style>@font-face{font-family:X;src:url(sumiu.woff2)}p{font-family:X}</style>' >> "$T/ruim.html"
F="$C/06-exportacoes/feed/clinica-teste_verao_feed_v01.png"
ST="$C/06-exportacoes/stories/clinica-teste_verao_stories_v01.png"
espera 0 "render feed" node "$S/renderizar.mjs" "$T/feed.html" "$F" --formato feed
espera 1 "par ausente é acusado" python3 "$S/verificar.py" pecas "$C/06-exportacoes"; contem "sem par"
espera 0 "render stories" node "$S/renderizar.mjs" "$T/stories.html" "$ST" --formato stories
espera 0 "peças válidas" python3 "$S/verificar.py" pecas "$C/06-exportacoes"
espera 1 "render não sobrescreve" node "$S/renderizar.mjs" "$T/feed.html" "$F" --formato feed
espera 2 "render acusa zona, imagem e fonte" node "$S/renderizar.mjs" "$T/ruim.html" "$T/ruim.png" --formato stories
contem "fora da zona segura"; contem "imagem não carregou"; contem "fonte não carregou"
espera 0 "versão seguinte" python3 "$S/projeto.py" arquivo --pasta "$C" --formato feed; contem "_v02.png"
mkdir -p "$C/04-editaveis"; : > "$C/04-editaveis/clinica-teste_verao_feed_v07.html"
espera 0 "editável ocupa a versão" python3 "$S/projeto.py" arquivo --pasta "$C" --formato Feed; contem "06-exportacoes/feed/clinica-teste_verao_feed_v08.png"; contem "04-editaveis/clinica-teste_verao_feed_v08"
: > "$C/04-editaveis/clinica-teste_verao_stories_v03.PSD"
espera 0 "editável sem exportação não é repetido" python3 "$S/projeto.py" arquivo --pasta "$C" --formato stories; contem "_stories_v04.png"
espera 1 "render recusa zona ads em 4:5" node "$S/renderizar.mjs" "$T/feed.html" "$T/x.png" --formato feed --zona ads
espera 1 "prévia recusa zona ads em 4:5" python3 "$S/verificar.py" previa "$F" --saida "$T/p" --zona ads
espera 0 "prévia stories" python3 "$S/verificar.py" previa "$ST" --saida "$C/05-previas" --zona ads; contem "zonas-ads"
espera 0 "prévia feed" python3 "$S/verificar.py" previa "$F" --saida "$C/05-previas"; contem "zonas-feed"
E="$C/06-exportacoes"; KV="$E/clinica-teste_verao_key-visual_v01.png"
magick -size 1920x1080 xc:'#123456' PNG24:"$KV"
espera 1 "corte na raiz sem medida é acusado" python3 "$S/verificar.py" pecas "$E"; contem "sem medida de referência"
espera 0 "corte na raiz com medida correta" python3 "$S/verificar.py" pecas "$E" --tamanho key-visual=1920x1080; contem "3 arquivo(s), 0 erro"
espera 1 "corte na raiz com medida errada" python3 "$S/verificar.py" pecas "$E" --tamanho key-visual=1200x628; contem "esperado 1200x628"
espera 1 "--apenas também confere a raiz" python3 "$S/verificar.py" pecas "$E" --apenas feed; contem "sem medida"
mv "$KV" "$E/clinica-teste_verao_1080x1080_v01.png"
espera 1 "medida no nome é conferida" python3 "$S/verificar.py" pecas "$E"; contem "esperado 1080x1080"
rm "$E/clinica-teste_verao_1080x1080_v01.png"; cp "$F" "$E/clinica-teste_verao_feed_v01.png"
espera 1 "feed fora da pasta é acusado" python3 "$S/verificar.py" pecas "$E"; contem "deve ficar em feed/"
rm "$E/clinica-teste_verao_feed_v01.png"
mkdir -p "$T/so/06-exportacoes/feed"; magick -size 1920x1080 xc:'#123456' PNG24:"$T/so/06-exportacoes/a_b_banner_v01.png"
espera 1 "--apenas sem peça no formato falha" python3 "$S/verificar.py" pecas "$T/so/06-exportacoes" --apenas feed --tamanho banner=1920x1080; contem "nenhuma peça"
magick -size 5x5 xc:red "$E/solto.gif"
espera 1 "GIF não passa sem conferência" python3 "$S/verificar.py" pecas "$E"; contem "não conferido"
rm "$E/solto.gif"; magick -size 10x10 xc:red PNG24:"$E/stories/clinica-teste_verao_stories_v09.png"
espera 1 "--apenas confere também a outra pasta" python3 "$S/verificar.py" pecas "$E" --apenas feed; contem "stories_v09"
rm "$E/stories/clinica-teste_verao_stories_v09.png"; mkdir "$T/fora"; ln -s "$T/fora" "$E/atalho"
espera 1 "pasta por link é acusada" python3 "$S/verificar.py" pecas "$E"; contem "link simbólico"
rm "$E/atalho"
K="$T/a/b/06-exportacoes"; mkdir -p "$K/feed" "$K/stories"
cp "$F" "$K/feed/a_b_feed_c01_v01.png"; cp "$ST" "$K/stories/a_b_stories_v01.png"
espera 0 "carrossel com stories de divulgação" python3 "$S/verificar.py" pecas "$K"
mkdir -p "$C/04-editaveis/clinica-teste_verao_banner_v06"; : > "$C/04-editaveis/clinica-teste_verao_story_v04.tar.gz"
espera 0 "pasta editável ocupa a versão" python3 "$S/projeto.py" arquivo --pasta "$C" --formato banner; contem "_banner_v07.png"
espera 0 "extensão dupla ocupa a versão" python3 "$S/projeto.py" arquivo --pasta "$C" --formato story; contem "_story_v05.png"
espera 0 "regras de setor regulado roteadas" grep -q "orgânica ou paga, com ou sem oferta" "$SKILL/SKILL.md"
espera 0 "bloqueio de condição sem dados" grep -q "não exporte peça que mostre a condição" "$SKILL/workflows/performance.md"

magick "$F" -resize 1000x "$C/06-exportacoes/feed/clinica-teste_verao_feed_x_v01.png"
espera 1 "dimensão errada é acusada" python3 "$S/verificar.py" pecas "$C/06-exportacoes"; contem "esperado 1080x1350"
pagina "$T/fonte.html" 1350 600 '<style>p{font-family:"FonteQueNaoExiste", serif}</style>'
espera 2 "fonte indisponível é acusada" node "$S/renderizar.mjs" "$T/fonte.html" "$T/fonte.png" --formato feed; contem "fonte indisponível"
pagina "$T/fonte-ok.html" 1350 600 '<style>p{font-family:"Arial"}</style>'
espera 0 "fonte instalada sem falso aviso" node "$S/renderizar.mjs" "$T/fonte-ok.html" "$T/fonte-ok.png" --formato feed
magick -size 200x200 xc:'#336699' "$T/pequena.png"; magick -size 900x900 xc:'#336699' "$T/grande.png"
pagina "$T/amp.html" 1350 600 '<img src="pequena.png" style="width:600px">'
espera 2 "imagem ampliada é acusada" node "$S/renderizar.mjs" "$T/amp.html" "$T/amp.png" --formato feed; contem "imagem ampliada 300%"
pagina "$T/bg.html" 1350 600 '<div style="width:800px;height:500px;background:url(pequena.png) center/cover"></div>'
espera 2 "fundo ampliado é acusado" node "$S/renderizar.mjs" "$T/bg.html" "$T/bg.png" --formato feed; contem "imagem ampliada 400%"
pagina "$T/nitida.html" 1350 600 '<img src="grande.png" style="width:600px"><div style="width:400px;height:300px;background:url(grande.png) center/cover"></div>'
espera 0 "imagem com resolução suficiente passa" node "$S/renderizar.mjs" "$T/nitida.html" "$T/nitida.png" --formato feed
M="$T/Brasa Dez/Combo de Verão"; mkdir -p "$M/06-exportacoes/feed" "$M/06-exportacoes/stories" "$M/04-editaveis"
espera 0 "pasta fora do padrão gera nome válido" python3 "$S/projeto.py" arquivo --pasta "$M" --formato feed; contem "brasa-dez_combo-de-verao_feed_v01.png"
cp "$F" "$M/06-exportacoes/feed/brasa-dez_combo-de-verao_feed_v01.png"; cp "$ST" "$M/06-exportacoes/stories/brasa-dez_combo-de-verao_stories_v01.png"
espera 0 "conferência aceita o nome derivado" python3 "$S/verificar.py" pecas "$M/06-exportacoes"
: > "$T/aprendizados.md"
espera 0 "aprendizados gerais apontados" env CDS_APRENDIZADOS="$T/aprendizados.md" python3 "$S/projeto.py" marca "Oficina Zeta"; contem "aprendizados gerais"
magick -size 200x100 xc:'#E5441C' "$T/fundo.png"
espera 0 "contraste medido na imagem" python3 "$S/verificar.py" contraste "#1B120F" --em "$T/fundo.png" --area 10,10,20x20; contem "pior ponto do fundo: #E5441C"
espera 1 "área fora da imagem falha" python3 "$S/verificar.py" contraste "#1B120F" --em "$T/fundo.png" --area 190,90,40x40
espera 0 "variação entra no nome" python3 "$S/projeto.py" arquivo --pasta "$M" --formato feed --variacao hook-b; contem "_feed_hook-b_v01.png"
espera 0 "carrossel tem nome próprio" python3 "$S/projeto.py" arquivo --pasta "$M" --formato feed --variacao c02; contem "_feed_c02_v01.png"
magick -size 100x100 xc:black -size 100x100 xc:white +append "$T/meio.png"
espera 1 "contraste usa o pior ponto" python3 "$S/verificar.py" contraste "#FFFFFF" --em "$T/meio.png" --area 40,10,120x40; contem "1.00:1"
magick -size 100x100 xc:none PNG32:"$T/vazia.png"
espera 1 "contraste recusa transparência" python3 "$S/verificar.py" contraste "#FFFFFF" --em "$T/vazia.png" --area 5,5,40x40; contem "transparência"
espera 1 "--area sem --em falha" python3 "$S/verificar.py" contraste "#fff" "#000" --area 1,1,2x2
magick -size 100x100 xc:'#336699' "$T/mini.png"; magick -size 300x300 xc:'#336699' "$T/media.png"
pagina "$T/sem-fp.html" 1350 600 '<img src="mini.png" style="width:800px;height:300px;object-fit:scale-down"><img src="mini.png" style="width:100px;height:100px;padding:100px"><img src="media.png" style="width:300px;transform:rotate(45deg)"><span style="display:none;font-family:NaoExibida">x</span><i style="font-family:-webkit-system-font">y</i>'
espera 0 "sem falso aviso: scale-down, padding, rotação, oculto" node "$S/renderizar.mjs" "$T/sem-fp.html" "$T/sem-fp.png" --formato feed
pagina "$T/pseudo.html" 1350 600 '<style>b::before{content:"";display:block;width:500px;height:300px;background:url(mini.png) center/cover}u::after{content:"preço";font-family:FonteDoPseudo}</style><b></b><u></u>'
espera 2 "pseudo-elementos são conferidos" node "$S/renderizar.mjs" "$T/pseudo.html" "$T/pseudo.png" --formato feed; contem "imagem ampliada"; contem "FonteDoPseudo"
pagina "$T/escala.html" 1350 600 '<div style="transform:scale(4);transform-origin:0 0"><img src="mini.png" style="width:100px"></div>'
espera 2 "ampliação por transformação é acusada" node "$S/renderizar.mjs" "$T/escala.html" "$T/escala.png" --formato feed; contem "400%"

# nenhuma estética de projeto pode virar parte da skill
espera 1 "sem estética de projeto na skill" grep -rniE "LAB Fluxo|Bodoni|cord[aã]o|desfa[cç]a o n[oó]|vermelho-alaranjado|fraunces" "$SKILL" --include='*.md' --include='*.py' --include='*.mjs' --include='*.json' --exclude=config.local.json
espera 0 "módulo de elementos autorais roteado" grep -q "knowledge/elementos-autorais.md" "$SKILL/SKILL.md"
espera 1 "sem estética do segundo laboratório" grep -rniE "crosta|shrikhand|barlow|rendad|cheddar|hamb[uú]rguer|burger|smash|#123A2C|#F6E3A8|#F2A62B" "$SKILL" --include='*.md' --include='*.py' --include='*.mjs' --include='*.json' --exclude=config.local.json
espera 1 "sem preço nem ranking de modelo na skill" grep -rniE "sunburst|seedream|nano banana|flux[ .-]?[0-9]|US\$ ?[0-9]|[0-9] cr[eé]ditos" "$SKILL" --include='*.md' --exclude=CHANGELOG.md
espera 0 "regra de gasto centralizada" python3 - "$SKILL" <<'PY'
import re, sys
from pathlib import Path
s = Path(sys.argv[1]); centro = s / "integrations/creditos.md"; c = centro.read_text()
itens = ["Ferramenta e modelo", "Justificativa", "Quantidade", "Custo total estimado", "Saldo disponível", "Saldo estimado depois", "Alternativas gratuitas ou mais econômicas"]
falta = [i for i in itens if "**%s**" % i not in c]
assert not falta, "itens do pedido ausentes: %s" % falta
for marca in ("qualquer que seja o valor", "## Orçamento por projeto ou campanha", "**sem pedir confirmação individual**", "**não passe do limite**", "**Autônomo:**"):
    assert marca in c, "regra central sem: " + marca
nucleo = (s / "SKILL.md").read_text()
assert "de qualquer valor" in nucleo and "| `integrations/creditos.md` |" in nucleo, "núcleo não aponta a regra"
ruins = []
for md in s.rglob("*.md"):
    if md == centro or md.name == "CHANGELOG.md": continue
    for n, l in enumerate(md.read_text().splitlines(), 1):
        limiar = re.search(r"\d ?% do saldo|gasto relevante|custo relevante", l, re.I)
        propria = re.search(r"créditos|\bgast", l, re.I) and re.search(r"autoriz|confirm|\bteto\b", l, re.I) and "integrations/creditos.md" not in l
        if limiar or propria: ruins.append("%s:%d" % (md.name, n))
assert not ruins, "regra de gasto fora do módulo central: %s" % ruins
PY
espera 0 "versão, tamanho e roteamento sob demanda" python3 - "$SKILL" <<'PY'
import re, sys
from pathlib import Path
s = Path(sys.argv[1]); nucleo = (s / "SKILL.md").read_text()
v = re.search(r"^# Creative Design Studio v([\d.]+)$", nucleo, re.M).group(1)
assert re.search(r"^## ([\d.]+)", (s / "CHANGELOG.md").read_text(), re.M).group(1) == v, "versão difere do CHANGELOG"
assert len(nucleo.splitlines()) <= 90, "SKILL.md deixou de ser enxuto"
grandes = [p.name for d in ("workflows", "knowledge", "integrations", "quality") for p in (s / d).glob("*.md") if len(p.read_text().splitlines()) > 80]
assert not grandes, "módulos longos: %s" % grandes
tabela = nucleo.split("## Roteamento")[1].split("## Scripts")[0]
for m in ("integrations/geracao-imagem.md", "knowledge/fotografia-produto.md", "integrations/creditos.md"):
    assert any(m in l and l.startswith("|") for l in tabela.splitlines()), "sem linha de roteamento: " + m
sempre = [l for l in tabela.splitlines() if "sempre" in l.lower()]
assert not any("geracao-imagem" in l or "fotografia-produto" in l for l in sempre), "módulo especializado carregado sempre"
temas = {
 "comparar modelos": ("integrations/geracao-imagem.md", "## 4. Comparar modelos"),
 "escolha de rota": ("integrations/geracao-imagem.md", "## 2. Escolher a rota"),
 "foto de produto e alimento": ("knowledge/fotografia-produto.md", "## Alimentos e bebidas"),
 "não destrutivo": ("knowledge/manipulacao-fotografica.md", "## Edição não destrutiva"),
 "máscaras e tipografia": ("knowledge/manipulacao-fotografica.md", "## Produto à frente da tipografia"),
 "elemento do produto": ("knowledge/elementos-autorais.md", "## Derivar do próprio produto"),
 "sofisticação e remoção": ("knowledge/elementos-autorais.md", "**Reduza ou remova**"),
 "nova geração": ("integrations/geracao-imagem.md", "## 5. Vale outra geração?"),
 "foto em vários formatos": ("workflows/producao.md", "A mesma fotografia pode servir"),
 "extensão de cenário": ("knowledge/manipulacao-fotografica.md", "## Extensão de cenário"),
 "pesquisa do nicho": ("workflows/referencias.md", "**Pesquisa do nicho**"),
 "licenças de fontes": ("knowledge/tipografia.md", "## Licença antes de usar"),
 "licenças de ativos": ("workflows/producao.md", "## Licença de ativos"),
 "preservação": ("workflows/producao.md", "## Preservação de originais e editáveis"),
}
falta = [k for k, (f, marca) in temas.items() if marca not in (s / f).read_text()]
assert not falta, "temas sem lugar: %s" % falta
PY

espera 0 "contraste alto" python3 "$S/verificar.py" contraste "#fff" "#000"; contem "21.00"
espera 1 "contraste insuficiente" python3 "$S/verificar.py" contraste "#999999" "#aaaaaa"

if [ -n "${CDS_GUARDAR_PREVIAS:-}" ]; then cp "$F" "$ST" "$C"/05-previas/*zonas* "$CDS_GUARDAR_PREVIAS"/; fi
echo; [ "$falhas" = 0 ] && echo "TUDO OK" || echo "$falhas falha(s)"
exit "$falhas"
