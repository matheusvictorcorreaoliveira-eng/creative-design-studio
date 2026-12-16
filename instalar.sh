#!/bin/sh
# Instala a creative-design-studio + biblioteca da Rottweiler Raiz em outro Mac.
# Uso: sh instalar.sh ["/caminho/da/pasta/de/trabalho"]   (padrão: ~/DIRETOR DE ARTE)
set -e
AQUI="$(cd "$(dirname "$0")" && pwd)"
TRAB="${1:-$HOME/DIRETOR DE ARTE}"
SK="$HOME/.claude/skills/creative-design-studio"
mkdir -p "$HOME/.claude/skills" "$TRAB/clientes" "$TRAB/validacao"
if [ -d "$SK" ]; then mv "$SK" "$SK.bak-$(date +%Y%m%d%H%M%S)"; echo "skill anterior guardada como backup"; fi
cp -R "$AQUI/skill/creative-design-studio" "$SK"
# clientes: não sobrescreve arquivos que já existam
for c in "$AQUI"/clientes/*; do rsync -a --ignore-existing "$c" "$TRAB/clientes/"; done
for f in "$AQUI"/aprendizados/*.md; do [ -f "$TRAB/validacao/$(basename "$f")" ] || cp "$f" "$TRAB/validacao/"; done
cat > "$SK/config.local.json" <<J
{
  "raiz": "$TRAB/clientes",
  "bibliotecas_externas": [],
  "aprendizados": "$TRAB/validacao/aprendizado.md"
}
J
# memória do Claude Code ligada à pasta de trabalho
COD=$(printf '%s' "$TRAB" | sed 's/[^A-Za-z0-9]/-/g')
MEM="$HOME/.claude/projects/$COD/memory"; mkdir -p "$MEM"
for f in "$AQUI"/memoria/*.md; do [ -f "$MEM/$(basename "$f")" ] || cp "$f" "$MEM/"; done
echo "Pronto. Skill: $SK"
echo "Pasta de trabalho: $TRAB (abra o Claude Code nela)"
python3 "$SK/scripts/projeto.py" raiz || true
python3 "$SK/scripts/verificar.py" ambiente || true
