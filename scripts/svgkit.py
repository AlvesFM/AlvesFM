"""Kit mínimo para desenhar os SVGs do perfil ALVESFM.

- Paleta e helpers de moldura compartilhados por todos os cartões.
- Texto desenhado com os glifos de scripts/glyphs.json (gerado por build_fonts.py),
  reaproveitando cada letra com <use> para manter os arquivos leves.

Somente biblioteca padrão: roda tanto localmente quanto no GitHub Actions.
"""
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# ── Identidade: azul radiante ───────────────────────────────────────────────────────────────────────────────────
BG = "#050816"
BG_2 = "#0A1024"
BLUE_2 = "#164BFF"
BLUE = "#0066FF"
NEON = "#00A3FF"
CYAN = "#00D9FF"
VIOLET = "#7B61FF"  # só em pequenos detalhes
TEXT = "#EAF4FF"
TEXT_2 = "#9DB2D3"
LINE = "#16264A"

SANS = "sora-600"
SANS_BOLD = "sora-700"
SANS_BLACK = "sora-800"
SANS_REG = "sora-400"
MONO = "mono-400"
MONO_MED = "mono-500"
MONO_BOLD = "mono-700"

_FONTS = json.loads((ROOT / "glyphs.json").read_text(encoding="utf-8"))


def fmt(v):
    """Número curto para atributos SVG."""
    if isinstance(v, float):
        s = f"{v:.2f}".rstrip("0").rstrip(".")
        return s if s not in ("-0", "") else "0"
    return str(v)


class Doc:
    """Um documento SVG. Junte partes com add() e chame render()."""

    def __init__(self, w, h, title, desc=""):
        self.w, self.h = w, h
        self.title, self.desc = title, desc
        self.defs = []
        self.body = []
        self.style = []
        self._glyphs = {}
        self._uid = 0

    # ── utilidades ──
    def uid(self, prefix="e"):
        self._uid += 1
        return f"{prefix}{self._uid}"

    def add(self, *parts):
        self.body.extend(parts)
        return self

    def define(self, *parts):
        self.defs.extend(parts)
        return self

    def css(self, rules):
        self.style.append(rules)
        return self

    # ── texto ──
    def measure(self, text, font=SANS, size=16, ls=0):
        f = _FONTS[font]
        units = sum(f["glyphs"].get(ch, f["glyphs"]["?"])[0] for ch in text)
        return units * size / f["upm"] + ls * max(len(text) - 1, 0)

    def wrap(self, text, width, font=SANS_REG, size=16, ls=0):
        lines, cur = [], ""
        for word in text.split():
            trial = f"{cur} {word}".strip()
            if cur and self.measure(trial, font, size, ls) > width:
                lines.append(cur)
                cur = word
            else:
                cur = trial
        if cur:
            lines.append(cur)
        return lines

    def _glyph_id(self, font, ch):
        key = (font, ch)
        if key not in self._glyphs:
            gid = f"{font.replace('-', '')}_{ord(ch):x}"
            d = _FONTS[font]["glyphs"][ch][1]
            self._glyphs[key] = (gid, d)
        return self._glyphs[key][0]

    def text(self, text, x, y, font=SANS, size=16, fill=TEXT, anchor="start", ls=0, attrs=""):
        """Texto vetorial. y é a linha de base."""
        f = _FONTS[font]
        k = size / f["upm"]
        width = self.measure(text, font, size, ls)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        cursor, uses = 0.0, []
        for ch in text:
            glyph = f["glyphs"].get(ch) or f["glyphs"]["?"]
            if ch != " " and glyph[1]:
                gid = self._glyph_id(font, ch if ch in f["glyphs"] else "?")
                uses.append(f'<use xlink:href="#{gid}" x="{round(cursor)}"/>')
            cursor += glyph[0] + ls / k
        fill_attr = f' fill="{fill}"' if fill else ""
        return (
            f'<g transform="translate({fmt(float(x))} {fmt(float(y))}) scale({k:.5f} -{k:.5f})"{fill_attr} {attrs}>'
            + "".join(uses)
            + "</g>"
        )

    def text_path(self, text, x, y, font=SANS, size=16, anchor="start", ls=0):
        """Contorno do texto como um único caminho em coordenadas finais (sem transform).
        Assim gradientes cobrem a palavra inteira e o desenho fica nítido em qualquer escala."""
        f = _FONTS[font]
        k = size / f["upm"]
        width = self.measure(text, font, size, ls)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        out, cursor = [], 0.0
        for ch in text:
            adv, d = f["glyphs"].get(ch) or f["glyphs"]["?"]
            ox = x + cursor * k
            tokens = re.findall(r"[A-Za-z]|-?[\d.]+", d)
            cmd, nums = None, []
            for tok in tokens + ["Z"]:
                if tok.isalpha():
                    if cmd:
                        out.append(cmd + _xy(cmd, nums, ox, y, k))
                    cmd, nums = tok, []
                else:
                    nums.append(float(tok))
            cursor += adv + ls / k
        return "".join(out)

    def gradient_text(self, text, x, y, gradient_id, font=SANS_BOLD, size=40, anchor="start", ls=0,
                      attrs="", shine=False):
        """Texto vetorial preenchido por um gradiente contínuo, com reflexo opcional."""
        d = self.text_path(text, x, y, font, size, anchor, ls)
        out = f'<path d="{d}" fill="url(#{gradient_id})" {attrs}/>'
        if shine:
            sid = self.uid("shine")
            self.define(
                f'<linearGradient id="{sid}" x1="0" y1="0" x2="1" y2=".25">'
                '<stop offset=".40" stop-color="#fff" stop-opacity="0"/>'
                '<stop offset=".5" stop-color="#fff" stop-opacity=".6"/>'
                '<stop offset=".60" stop-color="#fff" stop-opacity="0"/>'
                '<animateTransform attributeName="gradientTransform" type="translate" '
                'values="-1 0;-1 0;1 0" keyTimes="0;.55;1" dur="7s" repeatCount="indefinite"/></linearGradient>'
            )
            out += f'<path d="{d}" fill="url(#{sid})"/>'
        return out

    # ── molduras ──
    def frame(self, x=0, y=0, w=None, h=None, r=22, glow=True, border_id=None, beam=0.0):
        """Painel de vidro escuro com borda em gradiente."""
        w = w or self.w
        h = h or self.h
        gid = self.uid("glass")
        bid = border_id or self.uid("border")
        self.define(
            f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#0B1838" stop-opacity=".92"/>'
            f'<stop offset="1" stop-color="{BG}" stop-opacity=".96"/></linearGradient>'
        )
        if not border_id:
            self.define(
                f'<linearGradient id="{bid}" x1="0" y1="0" x2="1" y2="1">'
                f'<stop offset="0" stop-color="{BLUE}" stop-opacity=".85"/>'
                f'<stop offset=".5" stop-color="{NEON}" stop-opacity=".35"/>'
                f'<stop offset="1" stop-color="{CYAN}" stop-opacity=".6"/></linearGradient>'
            )
        parts = [
            f'<rect x="{fmt(x + .5)}" y="{fmt(y + .5)}" width="{fmt(w - 1)}" height="{fmt(h - 1)}" rx="{r}" '
            f'fill="url(#{gid})" stroke="url(#{bid})" stroke-width="1"/>'
        ]
        if glow:
            # brilho fino no topo, como luz refletida no vidro
            parts.append(
                f'<path d="M{fmt(x + r)} {fmt(y + 1)} H{fmt(x + w - r)}" stroke="#FFFFFF" '
                f'stroke-opacity=".10" stroke-width="1"/>'
            )
        if beam:
            # feixe de luz percorrendo a borda (beam = segundos de atraso)
            if "beamGrad" not in "".join(self.defs):
                self.define('<linearGradient id="beamGrad" x1="0" y1="0" x2="1" y2="0">'
                            f'<stop offset="0" stop-color="{NEON}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>')
            parts.append(
                f'<rect x="{fmt(x + .5)}" y="{fmt(y + .5)}" width="{fmt(w - 1)}" height="{fmt(h - 1)}" rx="{r}" '
                f'stroke="url(#beamGrad)" stroke-width="1.6" stroke-linecap="round" pathLength="1000" '
                f'stroke-dasharray="70 930" opacity=".9">'
                f'<animate attributeName="stroke-dashoffset" values="0;-1000" dur="9s" begin="{-beam:.1f}s" repeatCount="indefinite"/></rect>'
            )
        return "".join(parts)

    def render(self):
        glyph_defs = "".join(f'<path id="{gid}" d="{d}"/>' for gid, d in self._glyphs.values())
        style = f"<style>{''.join(self.style)}</style>" if self.style else ""
        desc = f'<desc id="d">{escape(self.desc)}</desc>' if self.desc else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img" '
            f'aria-labelledby="t d" fill="none">'
            f'<title id="t">{escape(self.title)}</title>{desc}'
            f"{style}<defs>{glyph_defs}{''.join(self.defs)}</defs>{''.join(self.body)}</svg>\n"
        )

    def save(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(self.render(), encoding="utf-8")
        return Path(path)


def _xy(cmd, nums, ox, oy, k):
    """Converte números de um comando de caminho (unidades da fonte, y para cima) em px."""
    if cmd == "Z":
        return ""
    if cmd == "H":
        return " ".join(fmt(round(ox + n * k, 2)) for n in nums)
    if cmd == "V":
        return " ".join(fmt(round(oy - n * k, 2)) for n in nums)
    pts = []
    for i in range(0, len(nums), 2):
        pts.append(f"{fmt(round(ox + nums[i] * k, 2))} {fmt(round(oy - nums[i + 1] * k, 2))}")
    return " ".join(pts)


def gradient(id_, stops, x1=0, y1=0, x2=1, y2=0, units="", extra=""):
    """<linearGradient>. stops = [(offset, cor) | (offset, cor, opacidade)]."""
    s = "".join(
        f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else "") + "/>"
        for o, c, *a in stops
    )
    u = f' gradientUnits="{units}"' if units else ""
    return f'<linearGradient id="{id_}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{extra}{s}</linearGradient>'


def radial(id_, stops, cx=.5, cy=.5, r=.5):
    s = "".join(
        f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a[0]}"' if a else "") + "/>"
        for o, c, *a in stops
    )
    return f'<radialGradient id="{id_}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>'
