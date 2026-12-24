"""Monta o card do globo: fundo + quadros do Three.js + HUD, em WebP animado.

Uso (depois de `node render.js`):  python3 compose.py [fps] [crf]
Saída: assets/globe.avif (AVIF animado, 600×540, mostrado a 400×360 ao lado do
cabeçalho) e assets/globe.png (primeiro quadro, para navegador sem AVIF).

AVIF (AV1) e não WebP/GIF: o AV1 aproveita o quadro anterior, e o globo inteiro
muda a cada quadro. O mesmo loop em WebP passava de 15 MB; em AVIF fica perto de 2 MB.

O fundo e o HUD são SVG desenhados com o svgkit do perfil (mesma paleta e
tipografia do cabeçalho) e rasterizados uma vez pelo Chromium. Cada quadro do
globo é somado ao fundo em modo "screen": a cena foi renderizada sobre preto puro,
então o que é brilho (atmosfera, conexões, estrelas) se soma ao fundo. Atrás do
planeta o fundo é apagado pela silhueta que o render.js salva (mask-globe.png).
"""
import math
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from svgkit import *  # noqa: E402,F401
from svgkit import Doc, gradient, radial  # noqa: E402

W, H = 400, 360          # tamanho do card no README
S = 2                    # quadros renderizados em 2x
OUT = HERE.parent.parent / "assets" / "globe.avif"
POSTER = OUT.with_suffix(".png")
FPS = int(sys.argv[1]) if len(sys.argv) > 1 else 20
CRF = int(sys.argv[2]) if len(sys.argv) > 2 else 40
OUT_SCALE = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5   # densidade final (1.5x = 600×540)
GOP = int(sys.argv[4]) if len(sys.argv) > 4 else FPS            # um quadro-chave por segundo
GLOBE_CX, GLOBE_CY = 200, 180            # centro aproximado do planeta no card


def background():
    d = Doc(W, H, "Globo · fundo")
    d.define(
        radial("gHalo", [(0, BLUE_2, .42), (.55, BLUE_2, .12), (1, BLUE_2, 0)]),
        radial("gCyan", [(0, CYAN, .22), (1, CYAN, 0)]),
        radial("gViolet", [(0, VIOLET, .16), (1, VIOLET, 0)]),
        radial("gridFade", [(0, "#fff", .9), (.65, "#fff", .25), (1, "#fff", 0)]),
        '<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">'
        '<path d="M32 0H0V32" stroke="#4D8DFF" stroke-opacity=".08" stroke-width="1"/></pattern>',
        f'<mask id="gridMask"><rect width="{W}" height="{H}" fill="url(#gridFade)"/></mask>',
    )
    d.add(
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
        f'<ellipse cx="{GLOBE_CX}" cy="{GLOBE_CY + 6}" rx="230" ry="200" fill="url(#gHalo)"/>',
        f'<ellipse cx="380" cy="20" rx="150" ry="110" fill="url(#gCyan)"/>',
        f'<ellipse cx="20" cy="350" rx="170" ry="120" fill="url(#gViolet)"/>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gridMask)"/>',
    )
    return d


def overlay():
    d = Doc(W, H, "Globo · HUD")
    d.define(gradient("edge", [(0, BLUE, .5), (.5, NEON, .3), (1, CYAN, .5)], x2=1, y2=1, units=""))
    parts = []
    for (x, y, sx, sy) in [(20, 20, 1, 1), (W - 20, 20, -1, 1), (20, H - 20, 1, -1), (W - 20, H - 20, -1, -1)]:
        parts.append(f'<path d="M{x} {y + 18 * sy}V{y}H{x + 18 * sx}" stroke="{BLUE}" stroke-width="1.5" stroke-opacity=".8"/>')
    parts.append(d.text("GLOBAL NETWORK", 46, 47, MONO_MED, 10.5, TEXT_2, ls=2.6))
    live_w = d.measure("LIVE", MONO_BOLD, 10.5, 2.6)
    parts.append(d.text("LIVE", W - 34 - live_w, 47, MONO_BOLD, 10.5, "#BFE3FF", ls=2.6))
    parts.append(f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="24" stroke="url(#edge)"/>')
    d.add(*parts)
    return d


def mask():
    d = Doc(W, H, "Globo · máscara")
    d.add(f'<rect width="{W}" height="{H}" rx="24" fill="#fff"/>')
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


def dot(img, cx, cy, r, color, alpha):
    """Ponto luminoso que pulsa (desenhado direto no quadro, em 2x)."""
    y0, y1, x0, x1 = int((cy - r * 3) * S), int((cy + r * 3) * S), int((cx - r * 3) * S), int((cx + r * 3) * S)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    dist = np.hypot(xx - cx * S, yy - cy * S) / (r * S)
    a = (np.clip(1.2 - dist, 0, 1) + np.clip(1 - dist / 3, 0, 1) * .35) * alpha
    reg = img[y0:y1, x0:x1, :3].astype(np.float32)
    img[y0:y1, x0:x1, :3] = (reg + (np.array(color, np.float32) - reg) * np.clip(a, 0, 1)[..., None]).astype(np.uint8)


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
         # quadro-chave a cada segundo: o navegador toca o AVIF animado como imagem e,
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
        pulse = .55 + .45 * math.sin(2 * math.pi * i / n * 16) ** 2     # 16 pulsos por volta: o loop fecha certinho
        dot(out, 36, 43.5, 2.6, (0x39, 0xDD, 0xF5), pulse)
        dot(out, W - 26, 43.5, 2.6, (0xE3, 0x4D, 0xCE), 1.45 - pulse)
        if i == 0:
            Image.fromarray(out).save(POSTER)
        ff.stdin.write(np.ascontiguousarray(out).tobytes())
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg falhou")
    print(f"{OUT} · {n} quadros · {OUT.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
