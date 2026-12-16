# Creative Design Studio — kit de instalação

Conteúdo:
- `skill/creative-design-studio` — a skill (v1.3.0), sem `config.local.json`.
- `clientes/rottweiler-raiz` — perfil da marca, histórico, aprovações, briefings, assets, editáveis e exportações das campanhas *Seu Rott* e *Live Filhote Chegou*.
- `aprendizados/` — aprendizados gerais do diretor de arte (vão para `<trabalho>/validacao/`).
- `memoria/` — memórias do Claude Code (preferências de trabalho), instaladas para a pasta de trabalho.

## Instalar no outro Mac

```bash
gh repo clone matheusvictorcorreaoliveira-eng/creative-design-studio
cd creative-design-studio
sh instalar.sh "$HOME/DIRETOR DE ARTE"
```

Depois, abra o Claude Code na pasta de trabalho. Requisitos: Python 3.9+, Node 22+, Google Chrome, ImageMagick 7 (`brew install imagemagick node`). As fontes usadas (DIN Condensed, Avenir Next, Avenir Next Condensed) vêm com o macOS.

A instalação guarda a skill que já existir como backup e não sobrescreve arquivos de clientes, aprendizados ou memórias já presentes.

Fora deste kit: a biblioteca de vídeo (`MATHEUS DESIGNER VIDEOS/clients`) e os outros clientes.

Repositório privado: contém fotos de cliente e de um convidado (Marcelo Miranda). Não torne público.
