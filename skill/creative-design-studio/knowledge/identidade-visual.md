# Identidade visual por marca

## Estrutura (criada por `projeto.py novo`)

```
<raiz>/<cliente>/
  _marca/
    perfil.md        # fonte da verdade, curto e consolidado
    historico.md     # log datado de correções e aprovações
    logos/ fontes/ elementos/ texturas/ fotos/ documentos/
    referencias-aprovadas/indice.md
  <campanha>/01-briefing … 06-exportacoes/{feed,stories}
```

`raiz`: veja `projeto.py raiz`. Se o disco não estiver montado, avise; não crie biblioteca paralela.

## Isolamento

- Antes de tudo: `projeto.py marca "Nome"`. Se houver nome parecido, confirme se é o mesmo cliente.
- Trabalho com vários clientes: conclua um por vez; ao trocar, releia o perfil e não carregue decisões do anterior.
- Assets só entram na peça se estiverem na pasta do próprio cliente (ou forem neutros e licenciados, copiados para `03-assets/`).

## Importar ou montar a marca

Fontes, em ordem de autoridade: arquivos e instruções do usuário → brandbook → bibliotecas externas já existentes (`projeto.py marca` aponta a correspondente, ex.: a da skill `video-editor`) → Drive/Figma/kit de marca → site → redes sociais → peças anteriores.

- Bibliotecas externas e kits em nuvem são **somente leitura**: copie o necessário para `_marca/`.
- Pesquise site e redes quando o perfil não responder à demanda atual; não faça auditoria completa sem necessidade.
- Marque a origem: **oficial** (veio do cliente/brandbook), **inferida** (extraída de site ou peça), **proposta** (sua, pendente). Nunca apresente inferida como oficial.
- Logo: preferir SVG/PDF; senão PNG transparente em alta. Sem arquivo adequado, peça; não vetorize automaticamente nem recrie. Registre variações e a versão correta para cada fundo.
- Cores: HEX exato do manual ou vetor; extração de JPG é inferida. Fontes: guarde o arquivo licenciado ou anote onde obter; substituta é registrada como substituta.
- Dados internos do cliente não vão para ferramentas externas além do necessário para a peça.

Sem identidade existente: proponha uma mínima (paleta, 2 fontes, tom), marque como "proposta" e peça aprovação.

## Aprendizado

| Evento | Registrar |
|---|---|
| Correção do usuário | `historico.md` (data, o pedido, o que mudar). Se for regra permanente, consolide em "Preferências e correções" do `perfil.md`. |
| Toda aprovação de peça | linha em `referencias-aprovadas/indice.md`: data, formato, versão, exportação e editável; o que não foi avaliado. |
| Aprovação de direção nova | além do índice, atualizar seções afetadas do perfil e guardar a referência. |
| Campanha concluída | uma linha no histórico de campanhas do perfil. |
| Restrição | seção "Restrições" imediatamente. |

### Alcance de cada devolutiva

| Nível | Alcance | Onde |
|---|---|---|
| A. ajuste | só esta peça | histórico da campanha |
| B. cliente | gosto, identidade ou restrição da marca | perfil do cliente |
| C. direção do usuário | padrão dele para qualquer cliente | aprendizados gerais |
| D. ofício | técnica, percepção, processo | aprendizados gerais |

O que o usuário disser sobre o alcance decide. Na dúvida, use o mais restrito e pergunte uma vez. Pedido repassado do cliente é B. Aprovação ensina o que foi elogiado, não cada decisão. Os aprendizados gerais ficam no arquivo que `projeto.py marca` informar (fora da skill; se não informar nenhum, registre no histórico da campanha e proponha configurar um): **sem** nome de cliente, cor, fonte de marca, texto, preço, asset ou receita estética. Um caso é candidato; confirma-se com casos independentes ou declaração do usuário; contraexemplo é anotado, não apagado; só entra na skill em nova versão autorizada. Conflito com a identidade do cliente: ela prevalece, salvo veto.

Correção pontual de uma peça não é regra: se houver dúvida, pergunte. Silêncio não é aprovação. Regra nova que contradiz antiga substitui a antiga no perfil (o histórico preserva).
