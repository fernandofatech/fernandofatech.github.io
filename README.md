# Rádio PU2TQF

Hub dos projetos de rádio abertos de Fernando Moretes, PU2TQF: firmwares para rádios portáteis, hotspots de voz
digital e sites de radioescuta. Em português, inglês e espanhol.

Publicado em <https://fernandofatech.github.io/>.

*English: hub of the open radio projects by Fernando Moretes, PU2TQF (handheld radio firmware, digital voice
hotspots and radio listening sites), in Portuguese, English and Spanish.*

## Como funciona

O visual e o gerador são os mesmos dos sites da Hacked Edition
([UV-5R Mini](https://github.com/fernandofatech/uv5r-mini-hacked) e
[UV-32](https://github.com/fernandofatech/wavex-uv32-hacked)): Python só com a biblioteca padrão, sem framework e
sem CDN.

| Caminho | O que é |
| --- | --- |
| `site/projetos.json` | a lista dos projetos (nome, imagem, situação, descrição nos três idiomas, links) |
| `site/tools/montar_paginas.py` | escreve `site/src/index.md` e `404.md` nos três idiomas a partir da lista |
| `site/gen.py` | gera o site em `site/_site` (mesmo gerador dos sites da Hacked Edition) |
| `site/site.json` | nome, menu, rodapé e redes |
| `site/static/` | `site.css` e `site.js` compartilhados, `hub.css` com os cartões, fontes Inter e JetBrains Mono (SIL OFL) |
| `site/src/img/cards/` | imagens dos cartões, 800x500, em JPEG e WebP |

```
python3 site/tools/montar_paginas.py
python3 site/gen.py
python3 -m http.server -d site/_site 8000
```

Projeto novo: acrescente em `site/projetos.json`, ponha a imagem em `site/src/img/cards/` e rode os dois comandos.
O workflow `pages.yml` publica a cada push na `main` e falha se `site/src` não estiver atualizado.

Endereço próprio: quando o DNS de `firmware.moretes.com` existir, configure o domínio nas configurações do Pages e
troque `url` em `site/site.json`.

## Licença

Código do site: MIT. As imagens dos cartões são telas e renders dos próprios projetos. Fontes sob SIL OFL 1.1.
