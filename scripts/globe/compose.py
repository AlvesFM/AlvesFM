"""Monta a metade do globo do cartão do topo: fundo + quadros do Three.js + cantos de HUD.

Uso (depois de `node render.js`):  python3 compose.py [fps] [crf]
Saída: assets/globe.avif (AVIF animado, 500×450, mostrado a 400×360 ao lado do
cabeçalho) e assets/globe.png (primeiro quadro, para navegador sem AVIF).

AVIF (AV1) e não WebP/GIF: o AV1 aproveita o quadro anterior, e o globo inteiro
muda a cada quadro. O mesmo loop em WebP passava de 15 MB; em AVIF fica perto de 2 MB.

O fundo e o HUD são SVG desenhados com o svgkit do perfil (mesma paleta e
tipografia do cabeçalho) e rasterizados uma vez pelo Chromium. Cada quadro do
globo é somado ao fundo em modo "screen": a cena foi renderizada sobre preto puro,
então o que é brilho (atmosfera, conexões, estrelas) se soma ao fundo. Atrás do
planeta o fundo é apagado pela silhueta que o render.js salva (mask-globe.png).
"""
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from svgkit import *  # noqa: E402,F401
from svgkit import Doc  # noqa: E402
from build_assets import CARD_H, CARD_W, HEADER_W, card_background, card_border, card_corners, card_defs  # noqa: E402

W, H = 400, 360          # tamanho do card no README
S = 2                    # quadros renderizados em 2x
OUT = HERE.parent.parent / "assets" / "globe.avif"
POSTER = OUT.with_suffix(".png")
FPS = int(sys.argv[1]) if len(sys.argv) > 1 else 20
CRF = int(sys.argv[2]) if len(sys.argv) > 2 else 40
OUT_SCALE = float(sys.argv[3]) if len(sys.argv) > 3 else 1.25  # densidade final (1.25x = 500×450)
GOP = int(sys.argv[4]) if len(sys.argv) > 4 else FPS // 2       # um quadro-chave a cada meio segundo
X0 = HEADER_W            # o globo é a fatia x 600–1000 do cartão do topo (ver build_assets.py)


def background():
    d = Doc(W, H, "Globo · fundo")
    d.define(*card_defs())
    d.add(card_background(X0))
    return d


def overlay():
    d = Doc(W, H, "Globo · HUD")
    d.define(*card_defs())
    parts = card_corners([(W - 20, -1)])
    parts.append(card_border(X0))
    d.add(*parts)
    return d


def mask():
    d = Doc(W, H, "Globo · máscara")
    d.add(f'<rect x="{-X0}" width="{CARD_W}" height="{CARD_H}" rx="24" fill="#fff"/>')
    return d


def rasterize(docs):
    """SVG → PNG em 2x pelo Chromium (o mesmo motor que mostra o README)."""
    tmp = HERE / "frames"
    tmp.mkdir(exist_ok=True)
    paths = []
    for name, doc in docs.items():
        svg = tmp / f"{name}.svg"
        doc.save(svg)
        paths.append((svg, tmp / f"{name}.png"))
    js = ("const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();"
          f"const p=await b.newPage({{viewport:{{width:{W},height:{H}}},deviceScaleFactor:{S}}});"
          + "".join(f"await p.goto('file://{s}');await p.screenshot({{path:'{o}',omitBackground:true}});" for s, o in paths)
          + "await b.close();})();")
    subprocess.run(["node", "-e", js], check=True, cwd=HERE)
    return {name: np.asarray(Image.open(o).convert("RGBA")) for name, (_, o) in zip(docs, paths)}


def main():
    layers = rasterize({"bg": background(), "hud": overlay(), "mask": mask()})
    bg = layers["bg"][..., :3].astype(np.uint16)
    # o fundo some atrás do planeta (senão o brilho do fundo "lava" o globo escuro)
    occ = np.asarray(Image.open(HERE / "frames" / "mask-globe.png").convert("L")).astype(np.uint16)[..., None]
    bg = bg * (255 - occ) // 255
    hud = layers["hud"]
    hud_rgb, hud_a = hud[..., :3].astype(np.uint16), hud[..., 3:4].astype(np.uint16)
    card_a = layers["mask"][..., 3]
    frames = sorted((HERE / "frames").glob("f*.jpg"))
    if not frames:
        sys.exit("Rode `node render.js` antes.")
    ff = subprocess.Popen(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba",
         "-s", f"{W * S}x{H * S}", "-r", str(FPS), "-i", "-",
         # cor e transparência (cantos arredondados) vão em dois fluxos AV1 no mesmo AVIF
         "-filter_complex", f"[0:v]scale={round(W * OUT_SCALE)}:{round(H * OUT_SCALE)}:flags=lanczos,format=yuva420p,split[c][a];[a]alphaextract[al]",
         "-map", "[c]", "-map", "[al]",
         # quadros-chave frequentes: o navegador toca o AVIF animado como imagem e,
         # com um GOP de 640 quadros, precisava refazer muita decodificação (travava no iPhone)
         "-c:v", "libaom-av1", "-crf", str(CRF), "-b:v", "0", "-g", str(GOP), "-keyint_min", str(GOP),
         "-cpu-used", "5", "-row-mt", "1", "-loop", "0", str(OUT)],
        stdin=subprocess.PIPE)
    n = len(frames)
    for i, f in enumerate(frames):
        g = np.asarray(Image.open(f).convert("RGB")).astype(np.uint16)
        rgb = 255 - (255 - bg) * (255 - g) // 255                      # screen
        rgb = (rgb * (255 - hud_a) + hud_rgb * hud_a) // 255           # HUD por cima
        out = np.dstack([rgb.astype(np.uint8), card_a])
        if i == 0:
            Image.fromarray(out).save(POSTER)
        ff.stdin.write(np.ascontiguousarray(out).tobytes())
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg falhou")
    print(f"{OUT} · {n} quadros · {OUT.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
