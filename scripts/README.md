# Como o perfil é gerado

Quase tudo o que aparece no README é SVG feito por estes scripts. O texto dos SVGs é
desenhado como vetor (com as fontes Sora e JetBrains Mono, licença OFL), então a
tipografia fica igual em qualquer navegador e no app do GitHub. Não há JavaScript
nem CSS externo: as animações são SVG nativo e funcionam dentro das regras do GitHub.
A exceção é o globo 3D do topo, que é um vídeo curto em AVIF animado (veja abaixo).

| Arquivo | O que faz |
| --- | --- |
| `build_assets.py` | Gera cabeçalho, terminal, ferramentas, cards de projeto, títulos, botões, separador e rodapé em `assets/`. Os textos ficam nas constantes do topo. |
| `generate_stats.py` | Gera `assets/generated/` (stats, streak, contribuições, linguagens) com dados reais da API do GitHub. Roda sozinho pelo GitHub Actions. |
| `svgkit.py` | Paleta ALVESFM, molduras de vidro e o desenho de texto. |
| `icons.py` | Ícones. Logos de Simple Icons (CC0) em `icons/`; ChatGPT, Antigravity, SQL, Power BI e Excel usam glifos próprios. |
| `build_fonts.py` | Converte as fontes de `fonts/` em `glyphs.json`. Só precisa rodar se trocar a fonte. |
| `globe/` | Globo 3D do topo: cena Three.js (`globe.html`), renderização quadro a quadro (`render.js`) e montagem do card em AVIF (`compose.py`). |

## Editar

```sh
python scripts/build_assets.py          # depois de mudar textos, projetos ou ferramentas
python scripts/generate_stats.py --placeholder   # recria os cartões "sincronizando"
```

Nenhuma dependência além do Python 3.10+. (`build_fonts.py` precisa de `pip install fonttools brotli`.)

## Globo 3D

O GitHub não roda JavaScript no README, então a cena Three.js é renderizada fora
dele, quadro a quadro, e vira um loop perfeito de 32 s em AVIF animado
(`assets/globe.avif`, ~1,4 MB, 500×450, um quadro-chave a cada meio segundo). No README ele fica ao lado do cabeçalho (60% + 40%).

```sh
cd scripts/globe
npm install                 # three, world-atlas, topojson-client (+ playwright)
node render.js 20 32        # 640 quadros em frames/ (WebGL por software, ~2 min)
python3 compose.py 20 40   # fps, crf (escala 1.25x e GOP de meio segundo por padrão) → assets/globe.avif e globe.png
```

Precisa de Node 18+, Chromium do Playwright, Python com numpy e Pillow, e ffmpeg com
libaom-av1. Depois de trocar o globo, suba o `?v=` no README para furar o cache.

## Novo projeto

Adicione um item em `PROJECTS` (`build_assets.py`). Para a imagem, salve um print
640×400 em JPG dentro de `assets/projects/` e aponte em `"image"`. Depois inclua o
card no README.md copiando o bloco de um projeto existente.

## Estatísticas

O workflow `.github/workflows/stats.yml` roda todo dia e quando estes scripts mudam.
Para rodar na hora: aba **Actions** › *Atualizar estatísticas do perfil* › **Run workflow**.
Por padrão usa só dados públicos. Para contar também contribuições privadas, crie um
token pessoal com escopo `read:user` e salve como secret `METRICS_TOKEN` no repositório.
