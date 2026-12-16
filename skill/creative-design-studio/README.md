# creative-design-studio

Skill pessoal do Claude Code: estúdio de design gráfico, direção de arte e criativos publicitários. O comportamento é definido em `SKILL.md`; este arquivo é para quem usa e mantém.

## Uso

```
/creative-design-studio Post de inauguração para a Padaria X, modo premium
```

Também ativa sozinha em pedidos de arte, anúncio, carrossel, stories ou identidade de campanha.

- **Cliente novo:** envie logo (SVG/PNG), cores, fontes, brandbook, site e exemplos.
- **Informações comerciais:** preço, condições, datas e contatos exatamente como devem sair.
- **Modos:** econômico, profissional (padrão), premium, performance.
- **Correções e aprovações:** diga "registre como regra da marca" ou "aprovado, salve a direção".

Os clientes ficam fora da skill e fora deste Git. Veja ou mude a pasta:

```bash
python3 ~/.claude/skills/creative-design-studio/scripts/projeto.py raiz
```

O placar local de testes de modelos de imagem (`placar-modelos.md`) fica na mesma pasta dos aprendizados gerais, fora deste Git.

`config.local.json` (ignorado pelo Git) guarda `raiz`, `bibliotecas_externas` (somente leitura) e, se desejado, `aprendizados` (arquivo de aprendizados gerais). As variáveis `CDS_RAIZ` e `CDS_APRENDIZADOS` têm precedência.

## Requisitos locais

Python 3.9+, Node 22+, Google Chrome (ou `CHROME_PATH`), ImageMagick 7. Sem pacotes pip ou npm. Conectores (Magnific, Figma, Canva, ElevenLabs, Meta Ads) são opcionais e verificados a cada uso.

## Manutenção

```bash
bash ~/.claude/skills/creative-design-studio/scripts/testar.sh
```

- `SKILL.md` contém só regras permanentes, modos e roteamento.
- Cada informação mora em um lugar: processo em `workflows/`, critério em `knowledge/`, ferramentas em `integrations/`, dimensões e zonas em `scripts/formatos.json`.
- Módulo novo precisa de uma linha no roteamento do `SKILL.md`; o autoteste acusa órfãos, caminhos quebrados e linhas duplicadas.
- Preferência de cliente vai no perfil dele, nunca na skill.
- Aprendizado de projeto entra na skill como princípio de processo, nunca como estética (elemento, paleta, fonte ou material); o autoteste acusa termos do laboratório.
- Mudou a skill: atualize `CHANGELOG.md`, a versão no título do `SKILL.md`, rode o teste, faça commit e crie a tag.
