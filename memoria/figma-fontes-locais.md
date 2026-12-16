---
name: figma-fontes-locais
description: Conector do Figma não carrega fontes instaladas no Mac; texto vivo se cria com plugin local no Figma desktop
metadata:
  type: reference
---

O `use_figma` (nuvem) não carrega fontes instaladas só no Mac do usuário (visto em 2026-11-27 com fontes de marca). O que funcionou: gerar de uma mesma especificação o HTML/PNG e um plugin local (manifest.json + code.js) e rodá-lo no Figma desktop (Plugins > Desenvolvimento > Importar do manifesto). O resultado ficou visualmente igual ao PNG. Menus funcionam em segundo plano; a janela "Abrir" do macOS exigiu controle de tela cheia (cmd+shift+g).

**Why:** evita descobrir a limitação só na hora de montar os editáveis.

**How to apply:** em entrega no Figma com fonte de marca, testar `loadFontAsync` antes de compor. Ver [[operacao-cds]].
