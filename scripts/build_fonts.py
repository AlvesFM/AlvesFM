"""Gera scripts/glyphs.json a partir das fontes em scripts/fonts/.

Os SVGs do perfil desenham o texto como caminhos vetoriais (e não com <text>),
porque imagens no GitHub não carregam fontes externas. Assim a tipografia fica
idêntica em qualquer navegador, sistema ou no app do GitHub.

Só é preciso rodar de novo se você trocar as fontes:
    pip install fonttools brotli
    python scripts/build_fonts.py
"""
import json
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent
FONTS = {
    "sora-400": "sora-latin-400-normal.woff2",
    "sora-600": "sora-latin-600-normal.woff2",
    "sora-700": "sora-latin-700-normal.woff2",
    "sora-800": "sora-latin-800-normal.woff2",
    "mono-400": "jetbrains-mono-latin-400-normal.woff2",
    "mono-500": "jetbrains-mono-latin-500-normal.woff2",
    "mono-700": "jetbrains-mono-latin-700-normal.woff2",
}
CHARS = [chr(c) for c in range(32, 127)] + [chr(c) for c in range(0xA0, 0x100)]
CHARS += list("→↗←↓↑·—–•●◆◇▌▸▹…“”‘’")


class RoundPen(SVGPathPen):
    """SVGPathPen com coordenadas inteiras (unidades da fonte) para arquivos menores."""

    def __init__(self, glyphset):
        super().__init__(glyphset, ntos=lambda v: str(round(v)))


def build_font(path):
    font = TTFont(path)
    cmap = font.getBestCmap()
    gs = font.getGlyphSet()
    hmtx = font["hmtx"]
    out = {
        "upm": font["head"].unitsPerEm,
        "asc": font["hhea"].ascent,
        "desc": font["hhea"].descent,
        "glyphs": {},
    }
    for ch in CHARS:
        name = cmap.get(ord(ch))
        if not name:
            continue
        pen = RoundPen(gs)
        gs[name].draw(pen)
        out["glyphs"][ch] = [hmtx[name][0], pen.getCommands()]
    return out


def main():
    data = {key: build_font(ROOT / "fonts" / file) for key, file in FONTS.items()}
    target = ROOT / "glyphs.json"
    target.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    missing = {k: [c for c in CHARS if c not in v["glyphs"]] for k, v in data.items()}
    print(f"ok: {target} ({target.stat().st_size // 1024} KB)")
    for k, m in missing.items():
        if m:
            print(f"  {k}: sem glifo para {''.join(m)!r}")


if __name__ == "__main__":
    main()
