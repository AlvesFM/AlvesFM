# Como o perfil é gerado

Tudo o que aparece no README é SVG feito por estes scripts. O texto dos SVGs é
desenhado como vetor (com as fontes Sora e JetBrains Mono, licença OFL), então a
tipografia fica igual em qualquer navegador e no app do GitHub. Não há JavaScript
nem CSS externo: as animações são SVG nativo e funcionam dentro das regras do GitHub.

| Arquivo | O que faz |
| --- | --- |
| `build_assets.py` | Gera cabeçalho, terminal, ferramentas, cards de projeto, títulos, botões, separador e rodapé em `assets/`. Os textos ficam nas constantes do topo. |
| `generate_stats.py` | Gera `assets/generated/` (stats, streak, contribuições, linguagens) com dados reais da API do GitHub. Roda sozinho pelo GitHub Actions. |
| `svgkit.py` | Paleta ALVESFM, molduras de vidro e o desenho de texto. |
| `icons.py` | Ícones. Logos de Simple Icons (CC0) em `icons/`; ChatGPT, Antigravity, SQL, Power BI e Excel usam glifos próprios. |
| `build_fonts.py` | Converte as fontes de `fonts/` em `glyphs.json`. Só precisa rodar se trocar a fonte. |

## Editar

```sh
python scripts/build_assets.py          # depois de mudar textos, projetos ou ferramentas
python scripts/generate_stats.py --placeholder   # recria os cartões "sincronizando"
```

Nenhuma dependência além do Python 3.10+. (`build_fonts.py` precisa de `pip install fonttools brotli`.)

## Novo projeto

Adicione um item em `PROJECTS` (`build_assets.py`). Para a imagem, salve um print
640×400 em JPG dentro de `assets/projects/` e aponte em `"image"`. Depois inclua o
card no README.md copiando o bloco de um projeto existente.

## Estatísticas

O workflow `.github/workflows/stats.yml` roda todo dia e quando estes scripts mudam.
Para rodar na hora: aba **Actions** › *Atualizar estatísticas do perfil* › **Run workflow**.
Por padrão usa só dados públicos. Para contar também contribuições privadas, crie um
token pessoal com escopo `read:user` e salve como secret `METRICS_TOKEN` no repositório.
