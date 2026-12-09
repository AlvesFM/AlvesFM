"""Gera todos os SVGs fixos do perfil em assets/.

    python scripts/build_assets.py

Para mudar textos, projetos ou ferramentas, edite as constantes logo abaixo
e rode o comando de novo. As estatísticas ficam em generate_stats.py.
"""
import base64
import math
import random
from pathlib import Path

from icons import icon
from svgkit import (
    BG, NEON, CYAN, LINE, VIOLET, MONO, MONO_BOLD, MONO_MED, BLUE, BLUE_2, SANS, SANS_BLACK,
    SANS_BOLD, SANS_REG, TEXT, TEXT_2, Doc, fmt, gradient, radial,
)

REPO = Path(__file__).resolve().parent.parent
ASSETS = REPO / "assets"
W = 1000

# ── Conteúdo ────────────────────────────────────────────────────────
NAME = "Felipe Alves"
STUDENT = "SYSTEMS ANALYSIS & DEVELOPMENT STUDENT"
STUDENT_LONG = "Systems Analysis & Development Student"
ROLE = "AI-Assisted Developer"
ROLE_2 = "Technology Enthusiast"
TAGLINE = "Building beyond limits."
NAME_SIZE = 70
INTERESTS = ["WEB", "AI", "AUTOMATION", "TECH"]

ABOUT = [
    "Systems Analysis and Development student.",
    "Desenvolvo sites para clientes de diferentes segmentos,",
    "com ferramentas de Inteligência Artificial no processo.",
    "Cuido do planejamento, do design e da implementação.",
]
FOLDERS = ["desenvolvimento-web/", "inteligencia-artificial/", "automacao/", "tecnologia/"]
STATUS = "aprimorando meus conhecimentos todos os dias"

AI_TOOLS = [("claude", "Claude", "Anthropic"), ("chatgpt", "ChatGPT", "OpenAI"),
            ("codex", "Codex", "OpenAI"), ("antigravity", "Antigravity", "Google")]
GROUPS = [
    ("LINGUAGENS & DADOS", [("python", "Python"), ("sql", "SQL")]),
    ("VERSIONAMENTO", [("git", "Git"), ("github", "GitHub")]),
    ("ANÁLISE DE DADOS", [("powerbi", "Power BI"), ("excel", "Excel")]),
]

PROJECTS = [
    {
        "slug": "torvya",
        "kicker": "NFC · QR CODE · PLATAFORMA",
        "name": "Torvya",
        "desc": "Empreendimento próprio, criado e desenvolvido em conjunto com outra "
                "pessoa: um projeto de tecnologia com soluções em NFC e uma plataforma digital.",
        "highlight": "Empreendimento próprio, criado e desenvolvido em conjunto com outra pessoa:",
        "badge": "DESENVOLVIDO EM CONJUNTO",
        "chips_label": "FOCO",
        "chips": ["NFC", "Plataforma digital"],
        "link": ("external", "torvya.app.br"),
        "image": None,
    },
    {
        "slug": "cardoso",
        "kicker": "SITE INSTITUCIONAL",
        "name": "Cardoso Pré-Moldados",
        "desc": "Site de uma página para uma empresa de pré-moldados: catálogo de "
                "produtos, pedido de orçamento pelo WhatsApp, imagens otimizadas, "
                "SEO e política de privacidade (LGPD).",
        "chips_label": "STACK",
        "chips": ["HTML", "CSS", "JavaScript", "Vercel"],
        "link": ("external", "cardosoprémoldadosdf.com.br"),
        "url_bar": "cardosoprémoldadosdf.com.br",
        "image": "projects/cardoso.jpg",
    },
    {
        "slug": "marcia-garcez",
        "kicker": "LANDING PAGE",
        "name": "Marcia Garcez Seguros",
        "desc": "Site para uma corretora de planos de saúde, focado em apresentar "
                "os planos e converter visitantes em contatos pelo WhatsApp.",
        "chips_label": "STACK",
        "chips": ["HTML", "CSS", "JavaScript"],
        "link": ("external", "marciagarcezseguros.com.br"),
        "url_bar": "marciagarcezseguros.com.br",
        "image": "projects/marcia-garcez.jpg",
    },
]

SECTIONS = [
    ("01", "WHOAMI", "Sobre mim", "sobre"),
    ("02", "TOOLKIT", "IA & Tecnologias", "stack"),
    ("03", "SELECTED WORK", "Projetos em destaque", "projetos"),
    ("04", "ACTIVITY", "Estatísticas no GitHub", "estatisticas"),
    ("05", "CONNECT", "Vamos conversar", "contato"),
]


# ── Peças reutilizáveis ─────────────────────────────────────────────
def brand_gradients(d):
    d.define(
        gradient("gBrand", [(0, "#9FD8FF"), (.35, BLUE), (.7, NEON), (1, CYAN)]),
        gradient("gBlueNeon", [(0, BLUE), (1, NEON)]),
        gradient("gLine", [(0, BLUE, 0), (.2, BLUE), (.6, NEON), (.85, CYAN), (1, CYAN, 0)]),
    )


def diamond(cx, cy, r, fill):
    return f'<path d="M{cx} {cy - r} {cx + r} {cy} {cx} {cy + r} {cx - r} {cy}z" fill="{fill}"/>'


def fade_in(begin, dur=.35):
    """Aparece em 'begin' segundos. Sem suporte a animação, o conteúdo já fica visível."""
    return (f'<animate attributeName="opacity" values="0;0;1" keyTimes="0;{begin / (begin + dur):.4f};1" '
            f'dur="{begin + dur:.2f}s" fill="freeze"/>')


def typing_clip(d, x, y, h, text, font, size, begin, cps=22):
    """clipPath que revela o texto letra a letra (efeito de digitação)."""
    cid = d.uid("type")
    widths = [d.measure(text[:i], font, size) for i in range(len(text) + 1)]
    dur = max(len(text) / cps, .3)
    values = ";".join(fmt(round(wd + 2, 1)) for wd in widths)
    full = fmt(round(widths[-1] + 4, 1))
    d.define(
        f'<clipPath id="{cid}"><rect x="{fmt(x)}" y="{fmt(y - h)}" height="{fmt(h * 1.5)}" width="{full}">'
        f'<animate attributeName="width" values="0;{values}" calcMode="discrete" begin="0s" '
        f'keyTimes="0;{";".join(f"{(begin + i / cps) / (begin + dur):.4f}" for i in range(len(widths)))}" '
        f'dur="{begin + dur:.2f}s" fill="freeze"/></rect></clipPath>'
    )
    return cid, begin + dur


def save(d, name):
    path = d.save(ASSETS / name)
    print(f"  {path.relative_to(REPO)}  {path.stat().st_size / 1024:.1f} KB")


# ── 1. Cabeçalho ────────────────────────────────────────────────────
def header():
    H = 360
    d = Doc(W, H, NAME, f"Systems Analysis and Development Student. {ROLE} | {ROLE_2}. {TAGLINE}")
    brand_gradients(d)
    d.define(
        radial("orbP", [(0, BLUE_2, .55), (.55, BLUE_2, .14), (1, BLUE_2, 0)]),
        radial("orbB", [(0, NEON, .5), (.6, NEON, .1), (1, NEON, 0)]),
        radial("orbC", [(0, CYAN, .35), (1, CYAN, 0)]),
        radial("core", [(0, "#FFFFFF"), (.25, "#BFE6FF"), (.6, BLUE), (1, BLUE_2, 0)]),
        radial("gridFade", [(0, "#fff", 1), (.7, "#fff", .35), (1, "#fff", 0)], cx=.7, cy=.45, r=.75),
        '<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">'
        '<path d="M32 0H0V32" stroke="#4D8DFF" stroke-opacity=".09" stroke-width="1"/></pattern>',
        '<mask id="gridMask"><rect width="1000" height="360" fill="url(#gridFade)"/></mask>',
        '<clipPath id="card"><rect width="1000" height="360" rx="24"/></clipPath>',
        gradient("scan", [(0, CYAN, 0), (.5, CYAN, .5), (1, CYAN, 0)]),
        gradient("shine", [(0, "#fff", 0), (.5, "#fff", .85), (1, "#fff", 0)]),
        gradient("chipFill", [(0, BLUE_2, .75), (1, NEON, .45)]),
        gradient("edge", [(0, BLUE, .5), (.5, NEON, .3), (1, CYAN, .5)], x2=1, y2=1, units=""),
    )

    # Fundo, orbes em movimento lento e grade
    bg = [
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
        '<g><ellipse cx="230" cy="70" rx="420" ry="300" fill="url(#orbP)"/>'
        '<animateTransform attributeName="transform" type="translate" values="0 0;40 25;0 0" dur="18s" repeatCount="indefinite"/></g>',
        '<g><ellipse cx="800" cy="280" rx="380" ry="260" fill="url(#orbB)"/>'
        '<animateTransform attributeName="transform" type="translate" values="0 0;-35 -20;0 0" dur="22s" repeatCount="indefinite"/></g>',
        '<ellipse cx="930" cy="60" rx="180" ry="140" fill="url(#orbC)" opacity=".7"/>',
        f'<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gridMask)"/>',
    ]

    # Elemento lateral: globo de IA em 3D
    cx, cy = 790, 160
    globe = ai_globe(d, cx, cy)

    # Texto
    x0 = 64
    brand_w = d.measure(NAME, SANS_BLACK, NAME_SIZE, 1)
    text = [
        # destaque: estudante de ADS
        f'<rect x="{x0}" y="56" width="{fmt(d.measure(STUDENT, MONO_BOLD, 14, 4) + 50)}" height="34" rx="17" '
        f'fill="url(#chipFill)" stroke="{CYAN}" stroke-opacity=".7"/>',
        f'<circle cx="{x0 + 19}" cy="73" r="4.5" fill="{CYAN}"><animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/></circle>',
        d.text(STUDENT, x0 + 33, 78, MONO_BOLD, 14, TEXT, ls=4),
        # nome com gradiente e reflexo passando (texto vetorial, nítido em qualquer tela)
        d.gradient_text(NAME, x0 - 3, 166, "gBrand", SANS_BLACK, NAME_SIZE, ls=1, shine=True),
        # cargo
        f'<rect x="{x0}" y="190" width="3" height="50" rx="1.5" fill="url(#gBlueNeon)"/>',
        d.text(ROLE, x0 + 18, 210, SANS, 23, TEXT),
        d.text(ROLE_2, x0 + 18, 236, SANS_REG, 17, TEXT_2),
    ]
    # frase de impacto digitada
    tag_x, tag_y = x0 + 24, 290
    cid, end = typing_clip(d, tag_x, tag_y, 22, TAGLINE, MONO_MED, 20, begin=1.0, cps=16)
    caret_x = tag_x + d.measure(TAGLINE, MONO_MED, 20) + 4
    text += [
        d.text(">", x0, tag_y, MONO_BOLD, 20, CYAN),
        f'<g clip-path="url(#{cid})">{d.text(TAGLINE, tag_x, tag_y, MONO_MED, 20, "#BFE3FF")}</g>',
        f'<rect x="{fmt(caret_x)}" y="{tag_y - 18}" width="10" height="22" fill="{CYAN}">'
        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.05s" repeatCount="indefinite"/></rect>',
    ]
    # rodapé tipo HUD
    hud_x = x0
    for i, word in enumerate(INTERESTS):
        if i:
            text.append(diamond(hud_x, 324.5, 2.5, BLUE))
            hud_x += 14
        text.append(d.text(word, hud_x, 329, MONO, 11.5, TEXT_2, ls=3))
        hud_x += d.measure(word, MONO, 11.5, 3) + 14

    # cantos de HUD, linha de varredura e borda
    corners = []
    for (x, y, sx, sy) in [(20, 20, 1, 1), (980, 20, -1, 1), (20, H - 20, 1, -1), (980, H - 20, -1, -1)]:
        corners.append(f'<path d="M{x} {y + 18 * sy}V{y}H{x + 18 * sx}" stroke="{BLUE}" stroke-width="1.5" stroke-opacity=".8"/>')
    scan = ('<rect x="0" y="-4" width="1000" height="2" fill="url(#scan)" opacity=".35">'
            '<animate attributeName="y" values="-10;370" dur="7s" repeatCount="indefinite"/></rect>')
    border = f'<rect x=".5" y=".5" width="999" height="{H - 1}" rx="24" stroke="url(#edge)"/>'

    d.add('<g clip-path="url(#card)">', *bg, *globe, *text, *corners, scan, "</g>", border)
    save(d, "header.svg")


def ai_globe(d, cx, cy, R=74):
    """Globo holográfico 3D.

    O SVG do GitHub não roda JavaScript, então a rotação 3D é pré-calculada aqui:
    cada ponto da rede é girado em torno de um eixo inclinado, projetado em
    perspectiva e animado quadro a quadro (SMIL). A profundidade controla brilho
    e tamanho, o que dá a sensação de volume real.
    """
    PURPLE_E = "#8A4DFF"   # roxo elétrico, só no globo
    FRAMES = 24
    TILT = math.radians(22)
    FOCAL = R * 4.2

    def project(p, ang):
        x, y, z = p
        ca, sa = math.cos(ang), math.sin(ang)
        x, z = x * ca + z * sa, -x * sa + z * ca           # gira no eixo Y
        ct, st = math.cos(TILT), math.sin(TILT)
        y, z = y * ct - z * st, y * st + z * ct           # inclina para a câmera
        k = FOCAL / (FOCAL - z)
        return cx + x * k, cy + y * k, z

    def track(points, dur, direction=1, phase=0.0):
        """Posições (x, y, z) de cada ponto em FRAMES+1 quadros."""
        out = []
        for p in points:
            fr = [project(p, direction * 2 * math.pi * i / FRAMES + phase) for i in range(FRAMES + 1)]
            out.append(fr)
        return out

    def depth(z, r=1.0):
        return (z / (R * r) + 1) / 2                      # 0 atrás, 1 na frente

    def n1(v):
        t = f"{v:.1f}"
        t = t[:-2] if t.endswith(".0") else t
        t = t.replace("-0.", "-.") if t.startswith("-0.") else (t[1:] if t.startswith("0.") else t)
        return "0" if t in ("-0", "") else t

    def dot_frames(tracks, size, frames):
        """Uma camada inteira de pontos num único <path>: cada ponto é um círculo feito de dois arcos
        cujo tamanho segue a profundidade (tamanho 0 = escondido). Uma animação só por camada,
        em vez de várias por ponto: é isso que deixa o globo leve."""
        res = []
        for f in range(frames + 1):
            parts = []
            for t in tracks:
                x, y, z = t[f]
                r = round(max(0.0, size(z)), 1)
                rr = n1(r)
                parts.append(f"M{n1(x - r)} {n1(y)}a{rr} {rr} 0 1 0 {n1(2 * r)} 0a{rr} {rr} 0 1 0 {n1(-2 * r)} 0z")
            res.append("".join(parts))
        return res

    def anim_path(attrs, frames, secs):
        return (f'<path {attrs} d="{frames[0]}"><animate attributeName="d" values="{";".join(frames)}" '
                f'dur="{secs}s" repeatCount="indefinite"/></path>')

    def fib(n, r):
        pts = []
        for i in range(n):
            yy = 1 - 2 * (i + .5) / n
            rad = math.sqrt(1 - yy * yy)
            th = i * math.pi * (3 - math.sqrt(5))
            pts.append((math.cos(th) * rad * r, yy * r, math.sin(th) * rad * r))
        return pts

    d.define(
        radial("halo", [(0, NEON, .5), (.45, BLUE, .16), (1, BLUE, 0)]),
        radial("ambC", [(0, CYAN, .22), (1, CYAN, 0)]),
        '<radialGradient id="shade" cx=".32" cy=".28" r=".95">'
        '<stop offset=".55" stop-color="#020414" stop-opacity="0"/><stop offset="1" stop-color="#020414" stop-opacity=".55"/></radialGradient>',
        radial("innerLight", [(0, "#7FD8FF", .35), (.5, NEON, .12), (1, NEON, 0)]),
        gradient("flare", [(0, "#FFFFFF", 0), (.5, "#FFFFFF", .9), (1, "#FFFFFF", 0)]),
        radial("disk", [(0, CYAN, .35), (.6, NEON, .1), (1, NEON, 0)]),
        radial("halo2", [(0, PURPLE_E, .28), (1, PURPLE_E, 0)]),
        '<radialGradient id="sphere" cx=".4" cy=".35" r=".7">'
        f'<stop offset="0" stop-color="#1550D8" stop-opacity=".30"/><stop offset=".6" stop-color="#0A1F66" stop-opacity=".28"/>'
        f'<stop offset=".92" stop-color="{NEON}" stop-opacity=".10"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".35"/></radialGradient>',
        gradient("rim", [(0, "#FFFFFF", .7), (.35, CYAN, .5), (.7, PURPLE_E, .15), (1, NEON, .45)], x2=1, y2=1),
        gradient("beam", [(0, CYAN, 0), (1, CYAN, .2)], x2=0, y2=1),
        radial("coreGlow", [(0, "#FFFFFF"), (.25, "#BFE6FF", .95), (.6, NEON, .35), (1, PURPLE_E, 0)]),
        radial("spec", [(0, "#FFFFFF", .4), (1, "#FFFFFF", 0)]),
    )
    out = []
    dur = 26
    base_y = cy + R + 70

    # ── luz ambiente, feixe e base holográfica (mesma posição de antes)
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R * 2.1:.0f}" fill="url(#halo)">'
               f'<animate attributeName="opacity" values=".8;1;.86;.97;.8" dur="7s" repeatCount="indefinite"/></circle>')
    out.append(f'<ellipse cx="{cx - 70}" cy="{cy + 46}" rx="{R * 1.6:.0f}" ry="{R * 1.1:.0f}" fill="url(#ambC)">'
               f'<animate attributeName="opacity" values=".6;1;.6" dur="9s" repeatCount="indefinite"/></ellipse>')
    out.append(f'<circle cx="{cx + 26}" cy="{cy - 18}" r="{R * 1.5:.0f}" fill="url(#halo2)">'
               f'<animate attributeName="opacity" values=".5;.9;.5" dur="8s" repeatCount="indefinite"/></circle>')
    out.append(f'<path d="M{cx - 34} {cy + R - 10}L{cx - 112} {base_y}H{cx + 112}L{cx + 34} {cy + R - 10}z" fill="url(#beam)"/>')
    for i, rx in enumerate((128, 96, 64)):                # anéis tracejados girando (giro em vez de redesenhar o tracejado)
        spin = [-1, 1, -1][i] * 360
        out.append(
            f'<g transform="translate({cx} {base_y}) scale(1 .2)"><circle r="{rx}" stroke="{[NEON, CYAN, PURPLE_E][i]}" '
            f'stroke-opacity="{.5 - i * .08:.2f}" stroke-dasharray="{["3 7", "18 6", "2 4"][i]}" vector-effect="non-scaling-stroke">'
            f'<animateTransform attributeName="transform" type="rotate" values="0;{spin}" dur="{[60, 48, 40][i]}s" repeatCount="indefinite"/></circle></g>'
        )
    out.append(f'<ellipse cx="{cx}" cy="{base_y}" rx="70" ry="13" fill="url(#disk)">'
               f'<animate attributeName="opacity" values=".7;1;.7" dur="4s" repeatCount="indefinite"/></ellipse>')
    out.append(f'<ellipse cx="{cx}" cy="{base_y}" rx="146" ry="29" stroke="{CYAN}" stroke-opacity=".35" stroke-dasharray="1 9"/>')
    rise = base_y - 4 - (cy + R + 2)
    for grp, (xs, gd, gb) in enumerate((((-32, 0, 32), 2.8, 0), ((-16, 16), 3.3, -1.5))):   # partículas subindo pelo feixe
        dots_ = "".join(f'<circle cx="{cx + dx}" cy="{base_y - 4 - (j * 23) % 40}" r="1.3"/>' for j, dx in enumerate(xs))
        out.append(f'<g fill="{CYAN}">{dots_}'
                   f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {-rise:.0f}" dur="{gd}s" begin="{gb}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;.9;0" dur="{gd}s" begin="{gb}s" repeatCount="indefinite"/></g>')
    out.append(f'<g transform="translate({cx} {base_y})"><ellipse rx="1" ry=".2" stroke="{CYAN}" stroke-width="1" vector-effect="non-scaling-stroke">'
               f'<animateTransform attributeName="transform" type="scale" values="30;150" dur="3.6s" repeatCount="indefinite"/>'
               f'<animate attributeName="opacity" values=".8;0" dur="3.6s" repeatCount="indefinite"/></ellipse></g>')

    # ── órbitas: metade de trás antes da esfera
    orbits = [(-16, 150, 34, NEON, 11, 2), (14, 126, 28, CYAN, 7.5, 1), (-58, 112, 22, PURPLE_E, 5.5, 2)]
    back, front = [], []
    for k, (ang, rx, ry, col, odur, n_sat) in enumerate(orbits):
        sway = [4, -5, 6][k]                               # precessão lenta e independente
        prec = (f'<animateTransform attributeName="transform" type="rotate" values="{ang};{ang + sway};{ang}" '
                f'dur="{[17, 13, 21][k]}s" repeatCount="indefinite"/>')
        g = f'<g transform="translate({cx} {cy})"><g transform="rotate({ang})">{prec}'
        back.append(g + f'<path d="M{rx} 0A{rx} {ry} 0 0 0 {-rx} 0" stroke="{col}" stroke-opacity=".2" stroke-width=".8" stroke-dasharray="2 5"/></g></g>')
        path = f"M{rx} 0A{rx} {ry} 0 0 1 {-rx} 0A{rx} {ry} 0 0 1 {rx} 0"
        sats = []
        for s_i in range(n_sat):
            begin = -odur * s_i / n_sat - k
            rr = [3.6, 2.6, 2][k] if s_i == 0 else 1.6
            fill = "#FFFFFF" if s_i == 0 and k == 0 else col
            glow = f'<circle r="{9 - k * 2}" fill="url(#coreGlow)" opacity=".5"/>' if s_i == 0 else ""
            sats.append(
                f'<g>{glow}<circle r="{rr}" fill="{fill}"/><animateMotion path="{path}" dur="{odur}s" begin="{begin:.2f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="1;1;.12;.12;1" keyTimes="0;.44;.56;.94;1" dur="{odur}s" begin="{begin:.2f}s" repeatCount="indefinite"/></g>')
        arc = f"M{rx} 0A{rx} {ry} 0 0 1 {-rx} 0"
        front.append(g + f'<path d="{arc}" stroke="{col}" stroke-opacity=".12" stroke-width="5" stroke-linecap="round"/>'
                     f'<path d="{arc}" stroke="{col}" stroke-opacity="{.5 if k == 2 else .8}" stroke-width="{[1.7, 1.3, 1.1][k]}"/>'
                     f'<ellipse rx="5" ry=".9" fill="#FFFFFF" opacity="0">'
                     f'<animateMotion path="{arc}" rotate="auto" keyPoints="0;0;1;1" keyTimes="0;.25;.75;1" calcMode="linear" dur="{[4.2, 3.1, 5.3][k]}s" repeatCount="indefinite"/>'
                     f'<animate attributeName="opacity" values="0;0;.85;.85;0;0" keyTimes="0;.24;.3;.7;.76;1" dur="{[4.2, 3.1, 5.3][k]}s" repeatCount="indefinite"/></ellipse>'
                     + "".join(sats) + "</g></g>")
    out += back

    # (a casca translúcida entra depois da metade de trás da rede, para dar profundidade)

    # meridianos e paralelos 3D (pré-calculados), com pulsos de energia
    def ring_path(points):
        return "M" + "L".join(f"{fmt(round(x, 1))} {fmt(round(y, 1))}" for x, y, _ in points) + "Z"

    seg = 30
    wire = []
    for lat in (-55, -28, 0, 28, 55):                      # paralelos: giram junto, mas a forma é estável
        r = math.radians(lat)
        pts = [project((R * math.cos(r) * math.cos(t), R * math.sin(r), R * math.cos(r) * math.sin(t)), 0)
               for t in [2 * math.pi * i / seg for i in range(seg)]]
        wire.append(f'<path d="{ring_path(pts)}" stroke="{NEON}" stroke-opacity="{.38 if lat == 0 else .2}"/>')
    half = FRAMES // 2                                     # um meridiano se repete a cada meia volta
    def meridian(m):
        frames = []
        for f_i in range(half + 1):
            ang = math.pi * f_i / half + m * math.pi / 6
            pts = [project((R * math.cos(t), R * math.sin(t), 0), ang)
                   for t in [2 * math.pi * i / seg for i in range(seg)]]
            frames.append(ring_path(pts))
        return frames
    mer = [meridian(m) for m in range(6)]                  # meridianos girando de verdade em 3D
    for ms, col, op in (((0, 2, 3, 5), CYAN, .32), ((1, 4), PURPLE_E, .4)):
        frames = ["".join(mer[m][f] for m in ms) for f in range(half + 1)]
        wire.append(anim_path(f'stroke="{col}" stroke-opacity="{op}"', frames, dur / 2))

    out += wire

    # rede digital: nós na superfície ligados aos vizinhos
    nodes = fib(34, R)
    edges = set()
    for i, p in enumerate(nodes):
        near = sorted(range(len(nodes)), key=lambda j: sum((a - b) ** 2 for a, b in zip(p, nodes[j])))
        for j in near[1:3]:
            edges.add(tuple(sorted((i, j))))
    tr = track(nodes, dur)
    net = []
    def edge_frames(tracks, pairs, frames):
        return [" ".join(f"M{tracks[i][f][0]:.1f} {tracks[i][f][1]:.1f}L{tracks[j][f][0]:.1f} {tracks[j][f][1]:.1f}"
                         for i, j in pairs) for f in range(frames + 1)]

    def split_frames(tracks, pairs, frames, want_front):
        """Arestas só da frente (ou só de trás); as outras viram segmentos de comprimento zero,
        mantendo a mesma estrutura de caminho para a interpolação funcionar."""
        res = []
        for f in range(frames + 1):
            parts = []
            for i, j in pairs:
                a, b = tracks[i][f], tracks[j][f]
                if ((a[2] + b[2]) / 2 >= 0) == want_front:
                    parts.append(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}")
                else:
                    parts.append(f"M{a[0]:.1f} {a[1]:.1f}L{a[0]:.1f} {a[1]:.1f}")
            res.append(" ".join(parts))
        return res

    pairs = sorted(edges)
    eb = split_frames(tr, pairs, FRAMES, False)
    ef = split_frames(tr, pairs, FRAMES, True)
    back_net = [f'<path stroke="{NEON}" stroke-opacity=".22" stroke-width=".7" d="{eb[0]}">'
                f'<animate attributeName="d" values="{";".join(eb)}" dur="{dur}s" repeatCount="indefinite"/></path>']
    net.append(f'<path stroke="{CYAN}" stroke-opacity=".5" stroke-width="1" d="{ef[0]}">'
               f'<animate attributeName="d" values="{";".join(ef)}" dur="{dur}s" repeatCount="indefinite"/></path>')
    def fade(z, lo, hi):                                   # 0 → 1 entre lo e hi (em unidades de R)
        return min(1.0, max(0.0, (z / R - lo) / (hi - lo)))
    size = lambda z: .9 + 2.0 * depth(z)                   # mais perto = maior
    # nós do lado de trás: atrás da casca, menores e apagados; somem ao virar para a frente
    back_net.append(anim_path(f'fill="{NEON}" fill-opacity=".45"',
                              dot_frames(tr, lambda z: size(z) * (1 - fade(z, -.2, .2)), FRAMES), dur))
    for col, pick in (("#FFFFFF", lambda i: i % 3 == 0 and i % 7 != 3), (CYAN, lambda i: i % 3 and i % 7 != 3),
                      (PURPLE_E, lambda i: i % 7 == 3)):
        sel = [t for i, t in enumerate(tr) if pick(i)]
        net.append(anim_path(f'fill="{col}"', dot_frames(sel, lambda z: size(z) * fade(z, -.2, .2), FRAMES), dur))
    out += back_net
    # casca translúcida, luz interna e sombreamento de volume
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#sphere)"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R * .8:.0f}" fill="url(#innerLight)">'
               f'<animate attributeName="opacity" values=".7;1;.75;.95;.7" dur="6.5s" repeatCount="indefinite"/></circle>')
    # camada interna: giroscópio de anéis finos girando em ritmos diferentes
    for k2, (rr, tilt, spd, colr) in enumerate([(.66, 62, 18, NEON), (.58, -48, 24, PURPLE_E), (.5, 8, 14, CYAN)]):
        out.append(f'<g><ellipse cx="{cx}" cy="{cy}" rx="{R * rr:.1f}" ry="{R * rr * .3:.1f}" stroke="{colr}" stroke-opacity=".28" '
                   f'transform="rotate({tilt} {cx} {cy})"/>'
                   f'<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};{360 if k2 % 2 == 0 else -360} {cx} {cy}" '
                   f'dur="{spd}s" repeatCount="indefinite"/></g>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#shade)"/>')
    out += net

    # feixes de energia ligando o núcleo à rede da superfície
    ray_nodes = (2, 9, 15, 22, 29)
    rays = ["".join(f"M{cx} {cy}L{n1(tr[n][f][0])} {n1(tr[n][f][1])}" for n in ray_nodes) for f in range(FRAMES + 1)]
    out.append(f'<path stroke="#BFF4FF" stroke-opacity=".3" d="{rays[0]}">'
               f'<animate attributeName="d" values="{";".join(rays)}" dur="{dur}s" repeatCount="indefinite"/>'
               f'<animate attributeName="opacity" values=".35;1;.35" dur="2.4s" repeatCount="indefinite"/></path>')

    # núcleo: cristal octaédrico girando no sentido contrário + energia
    rc = R * .3
    octa = [(rc, 0, 0), (-rc, 0, 0), (0, rc, 0), (0, -rc, 0), (0, 0, rc), (0, 0, -rc)]
    oedges = [(a, b) for a in range(6) for b in range(a + 1, 6) if a // 2 != b // 2]
    otr = track(octa, 14, direction=-1, phase=.4)
    out.append(f'<circle cx="{cx}" cy="{cy}" r="30" fill="url(#coreGlow)" opacity=".55">'
               f'<animate attributeName="r" values="24;34;24" dur="4.5s" repeatCount="indefinite"/>'
               f'<animate attributeName="opacity" values=".45;.7;.45" dur="4.5s" repeatCount="indefinite"/></circle>')
    of = edge_frames(otr, oedges, FRAMES)
    out.append(f'<path stroke="#DDF4FF" stroke-width="1.1" stroke-opacity=".85" stroke-linejoin="round" d="{of[0]}">'
               f'<animate attributeName="d" values="{";".join(of)}" dur="14s" repeatCount="indefinite"/></path>')
    ri = rc * .5                                           # cristal interno, girando ao contrário e mais rápido
    octi = [(ri, 0, 0), (-ri, 0, 0), (0, ri, 0), (0, -ri, 0), (0, 0, ri), (0, 0, -ri)]
    oitr = track(octi, 9, direction=1, phase=1.2)
    oif = edge_frames(oitr, oedges, FRAMES)
    out.append(f'<path stroke="{CYAN}" stroke-width=".9" stroke-opacity=".9" d="{oif[0]}">'
               f'<animate attributeName="d" values="{";".join(oif)}" dur="9s" repeatCount="indefinite"/></path>')
    out.append(f'<g opacity=".7"><rect x="{cx - 16}" y="{cy - .6}" width="32" height="1.2" fill="url(#flare)"/>'
               f'<rect x="{cx - .6}" y="{cy - 12}" width="1.2" height="24" fill="url(#flare)"/>'
               f'<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};45 {cx} {cy};0 {cx} {cy}" dur="10s" repeatCount="indefinite"/>'
               f'<animate attributeName="opacity" values=".35;.85;.35" dur="3.4s" repeatCount="indefinite"/></g>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="#FFFFFF">'
               f'<animate attributeName="r" values="2.6;4;2.6" dur="2.2s" repeatCount="indefinite"/></circle>')

    # partículas em uma casca externa, girando mais devagar e no sentido oposto (camada de profundidade)
    shell = fib(16, R * 1.28)
    str_ = track(shell, 40, direction=-1, phase=1.1)
    for col, pick in ((CYAN, lambda i: i % 4 != 1), (PURPLE_E, lambda i: i % 4 == 1)):
        sel = [t for i, t in enumerate(str_) if pick(i)]
        out.append(anim_path(f'fill="{col}" fill-opacity=".8"',
                             dot_frames(sel, lambda z: .35 + 1.25 * depth(z, 1.28), FRAMES), 40))

    # contorno iluminado e reflexo suave
    out.append(f'<ellipse cx="{cx - R * .38:.1f}" cy="{cy - R * .46:.1f}" rx="{R * .3:.1f}" ry="{R * .14:.1f}" '
               f'fill="url(#spec)" transform="rotate(-28 {cx - R * .38:.1f} {cy - R * .46:.1f})"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 2}" stroke="{CYAN}" stroke-opacity=".1" stroke-width="5"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" stroke="url(#rim)" stroke-width="1.4">'
               f'<animate attributeName="stroke-opacity" values=".85;1;.85" dur="5s" repeatCount="indefinite"/></circle>')
    # anel de HUD
    out.append(f'<g><circle cx="{cx}" cy="{cy}" r="{R + 22}" stroke="{NEON}" stroke-opacity=".3" stroke-dasharray="1 7"/>'
               f'<path d="M{cx + R + 22} {cy}A{R + 22} {R + 22} 0 0 1 {cx} {cy + R + 22}" stroke="{CYAN}" stroke-opacity=".6" stroke-width="1.4" stroke-linecap="round"/>'
               f'<path d="M{cx - R - 22} {cy}A{R + 22} {R + 22} 0 0 1 {cx - 18} {cy - R - 20}" stroke="{PURPLE_E}" stroke-opacity=".55" stroke-width="1.4" stroke-linecap="round"/>'
               f'<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="34s" repeatCount="indefinite"/></g>')
    out += front

    # poeira luminosa flutuando ao redor
    rnd = random.Random(11)
    for g_i in range(3):                                   # cada grupo sobe e some junto, em fases diferentes
        dd = (7.2, 8.6, 9.8)[g_i]
        dots_ = []
        for i in range(4):
            col = PURPLE_E if (g_i + i) % 4 == 1 else (CYAN if i % 2 else NEON)
            dots_.append(f'<circle cx="{cx + rnd.uniform(-170, 170):.0f}" cy="{cy + rnd.uniform(-10, 140):.0f}" '
                         f'r="{rnd.uniform(.9, 1.9):.1f}" fill="{col}"/>')
        out.append(f'<g>{"".join(dots_)}'
                   f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -70" dur="{dd}s" begin="{-g_i * 2.7:.1f}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="opacity" values="0;1;0" dur="{dd}s" begin="{-g_i * 2.7:.1f}s" repeatCount="indefinite"/></g>')
    return out


# ── 2. Separador e títulos de seção ─────────────────────────────────
def divider():
    d = Doc(W, 36, "Separador")
    brand_gradients(d)
    d.define(radial("dot", [(0, "#fff"), (.3, CYAN), (1, CYAN, 0)]))
    d.add(
        '<rect x="40" y="17.5" width="420" height="1" fill="url(#gLine)"/>',
        '<rect x="540" y="17.5" width="420" height="1" fill="url(#gLine)" transform="rotate(180 750 18)"/>',
        f'<g transform="rotate(45 500 18)"><rect x="492" y="10" width="16" height="16" stroke="{BLUE}" stroke-opacity=".8"/></g>',
        diamond(500, 18, 4, CYAN),
        diamond(476, 18, 2.5, VIOLET), diamond(524, 18, 2.5, NEON),
        '<circle cy="18" r="7" fill="url(#dot)"><animate attributeName="cx" values="40;460" dur="4s" repeatCount="indefinite"/>'
        '<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="4s" repeatCount="indefinite"/></circle>',
        '<circle cy="18" r="7" fill="url(#dot)"><animate attributeName="cx" values="960;540" dur="4s" repeatCount="indefinite"/>'
        '<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="4s" repeatCount="indefinite"/></circle>',
    )
    save(d, "divider.svg")


def section_titles():
    for num, code, title, slug in SECTIONS:
        d = Doc(W, 96, f"{num} · {title}")
        brand_gradients(d)
        d.define(gradient("travel", [(0, CYAN, 0), (.7, CYAN, .9), (1, "#FFFFFF")]))
        d.define(gradient("tail", [(0, BLUE, .7), (.6, NEON, .25), (1, NEON, 0)]))
        label = f"// {code}"
        title_w = d.measure(title, SANS_BOLD, 34)
        line_x = 4 + title_w + 28
        d.add(
            d.gradient_text(num, 6, 40, "gBlueNeon", MONO_BOLD, 22),
            d.text(label, 46, 40, MONO_MED, 14, TEXT_2, ls=3),
            d.text(title, 4, 84, SANS_BOLD, 34, TEXT),
            f'<rect x="{fmt(line_x)}" y="69.5" width="{fmt(W - 12 - line_x)}" height="1" fill="url(#tail)"/>',
            f'<rect y="69" width="60" height="3" rx="1.5" fill="url(#travel)"><animate attributeName="x" '
            f'values="{fmt(line_x)};{W - 80}" dur="5s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;0" dur="5s" repeatCount="indefinite"/></rect>',
            f'<circle cx="{fmt(line_x)}" cy="70" r="3" fill="{CYAN}">'
            f'<animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></circle>',
        )
        save(d, f"sections/{num}-{slug}.svg")


# ── 3. Terminal "sobre mim" ─────────────────────────────────────────
def terminal():
    size, lh, x0 = 20, 32, 40
    lines = []  # (tipo, conteúdo)
    lines += [("cmd", "whoami"), ("out_bold", f"{NAME}  ·  {STUDENT_LONG}"), ("gap", "")]
    lines += [("cmd", "cat sobre.md")] + [("out", t) for t in ABOUT] + [("gap", "")]
    lines += [("cmd", "ls interesses/"), ("dirs", FOLDERS), ("gap", "")]
    lines += [("cmd", "echo $STATUS"), ("status", STATUS)]
    H = 58 + 30 + sum(12 if k == "gap" else lh for k, _ in lines) + 20
    d = Doc(W, H, "Terminal: sobre Felipe Alves", " ".join(ABOUT))
    brand_gradients(d)
    d.add(d.frame(r=20, beam=1))
    # barra de título
    d.add(
        f'<path d="M1 54H999" stroke="{LINE}"/>',
        f'<circle cx="32" cy="27" r="6" fill="{BLUE}"/><circle cx="52" cy="27" r="6" fill="{NEON}"/>'
        f'<circle cx="72" cy="27" r="6" fill="{CYAN}"/>',
        d.text("felipe@portfolio: ~", 500, 32, MONO_MED, 14, TEXT_2, "middle", ls=1),
        d.text("zsh", 960, 32, MONO, 13, "#566A8E", "end"),
    )
    prompt = "felipe"
    pw = d.measure(prompt, MONO_BOLD, size)
    y, t = 58 + 34, .5
    for kind, content in lines:
        if kind == "gap":
            y += 12
            continue
        if kind == "cmd":
            cmd_x = x0 + pw + d.measure(" ~ $ ", MONO, size)
            cid, end = typing_clip(d, cmd_x, y, size + 4, content, MONO, size, begin=t + .25, cps=18)
            d.add(
                f'<g opacity="1">{fade_in(t, .15)}'
                + d.text(prompt, x0, y, MONO_BOLD, size, BLUE)
                + d.text(" ~ ", x0 + pw, y, MONO, size, NEON)
                + d.text("$ ", x0 + pw + d.measure(" ~ ", MONO, size), y, MONO, size, CYAN)
                + f'<g clip-path="url(#{cid})">{d.text(content, cmd_x, y, MONO, size, TEXT)}</g></g>'
            )
            t = end + .25
        elif kind == "out_bold":
            d.add(f'<g opacity="1">{fade_in(t)}{d.gradient_text(content, x0, y, "gBrand", MONO_BOLD, size + 1)}</g>')
            t += .12
        elif kind == "out":
            d.add(f'<g opacity="1">{fade_in(t)}{d.text(content, x0, y, MONO, size, TEXT_2)}</g>')
            t += .12
        elif kind == "dirs":
            x, parts = x0, []
            for i, folder in enumerate(content):
                parts.append(d.text(folder, x, y, MONO_MED, size - 1, CYAN if i % 2 else "#7CC4FF"))
                x += d.measure(folder, MONO_MED, size - 1) + 26
            d.add(f'<g opacity="1">{fade_in(t)}{"".join(parts)}</g>')
            t += .12
        elif kind == "status":
            w = d.measure(content, MONO, size)
            d.add(
                f'<g opacity="1">{fade_in(t)}'
                + d.text(content, x0, y, MONO, size, TEXT)
                + f'<rect x="{fmt(x0 + w + 6)}" y="{y - size + 2}" width="10" height="{size + 3}" fill="{CYAN}">'
                f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.05s" repeatCount="indefinite"/></rect></g>'
            )
        y += lh
    save(d, "terminal.svg")


# ── 4. Ferramentas ──────────────────────────────────────────────────
def tool_tile(d, x, y, w, h, key, name, sub=None, delay=0.0, big=False):
    s = 24 if big else 22
    box = 44 if big else 42
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#FFFFFF" fill-opacity=".025" stroke="#FFFFFF" stroke-opacity=".07"/>',
        f'<rect x="{x + 18}" y="{y + 16}" width="{box}" height="{box}" rx="14" fill="url(#tileFill)" stroke="url(#tileEdge)"/>',
        icon(key, x + 18 + (box - s) / 2, y + 16 + (box - s) / 2, s, TEXT),
        d.text(name, x + 18, y + h - (36 if sub else 22), SANS, 19 if big else 18, TEXT),
    ]
    if sub:
        parts.append(d.text(sub.upper(), x + 18, y + h - 16, MONO, 10.5, TEXT_2, ls=2))
    parts.append(
        f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="16" stroke="url(#gBrand)" opacity="0">'
        f'<animate attributeName="opacity" values="0;.9;0" dur="2.4s" begin="{delay:.1f}s;{delay + 9.6:.1f}s" repeatCount="indefinite"/></rect>'
    )
    return "".join(parts)


def stack():
    H = 444
    d = Doc(W, H, "IA e tecnologias que Felipe utiliza",
            "Claude, ChatGPT, Codex, Google Antigravity, Python, SQL, Git, GitHub, Power BI e Excel.")
    brand_gradients(d)
    d.define(
        gradient("tileFill", [(0, BLUE_2, .55), (1, NEON, .35)], x2=1, y2=1),
        gradient("tileEdge", [(0, BLUE, .9), (1, CYAN, .5)], x2=1, y2=1),
        radial("aiGlow", [(0, BLUE_2, .45), (1, BLUE_2, 0)], cx=.15, cy=0, r=.9),
    )
    # cartão de IA em destaque
    d.add(d.frame(0, 0, W, 214, r=22, beam=3))
    d.add(f'<rect x="1" y="1" width="998" height="212" rx="22" fill="url(#aiGlow)"/>')
    d.add(
        diamond(34, 36, 4.5, CYAN),
        d.text("AI · COPILOTS", 48, 40.5, MONO_MED, 13, TEXT_2, ls=3),
        d.text("Inteligência Artificial", 966, 41, SANS, 15, "#7F97BD", "end"),
    )
    tw, gap = (W - 64 - 3 * 18) / 4, 18
    for i, (key, name, vendor) in enumerate(AI_TOOLS):
        d.add(tool_tile(d, 32 + i * (tw + gap), 62, tw, 126, key, name, vendor, delay=i * 2.4, big=True))
    # três grupos
    cw, cg, top = (W - 2 * 20) / 3, 20, 232
    for gi, (label, tools) in enumerate(GROUPS):
        x = gi * (cw + cg)
        d.add(d.frame(x, top, cw, H - top, r=22))
        d.add(diamond(x + 30, top + 34, 4, NEON if gi != 1 else BLUE))
        d.add(d.text(label, x + 44, top + 39, MONO_MED, 12, TEXT_2, ls=2))
        iw = (cw - 48 - 14) / 2
        for ti, (key, name) in enumerate(tools):
            d.add(tool_tile(d, x + 24 + ti * (iw + 14), top + 56, iw, 132, key, name, delay=1.2 + gi * 2.4 + ti * .6))
    save(d, "stack.svg")


# ── 5. Projetos ─────────────────────────────────────────────────────
def chip(d, x, y, label, strong=False):
    w = d.measure(label, MONO_MED, 13) + 26
    fill = f'fill="{BLUE_2}" fill-opacity=".28"' if strong else 'fill="#FFFFFF" fill-opacity=".03"'
    return (f'<rect x="{fmt(x)}" y="{y}" width="{fmt(w)}" height="30" rx="15" {fill} stroke="{BLUE}" stroke-opacity=".45"/>'
            + d.text(label, x + 13, y + 20, MONO_MED, 13, TEXT)), w


def nfc_visual(d, x, y, w, h):
    """Arte do Torvya: foto oficial da Torvya Connect (versão pública, com QR de demonstração,
    public/produtos/connect-publico.png do repositório Torvya) flutuando com reflexo e ondas NFC."""
    data = base64.b64encode((ASSETS / "projects/torvya-connect.webp").read_bytes()).decode()
    href = f"data:image/webp;base64,{data}"
    d.define(
        radial("torvGlow", [(0, NEON, .6), (.5, BLUE_2, .25), (1, BLUE_2, 0)]),
        radial("plateShadow", [(0, "#000", .7), (1, "#000", 0)]),
        gradient("reflFade", [(0, "#071026", .15), (.7, "#071026", 1)], x2=0, y2=1),
    )
    size = 184
    px, py = x + 50, y + 14
    cx, cy = px + size / 2, py + size / 2
    base = py + size + 4
    clip = d.uid("panel")
    d.define(f'<clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/></clipPath>')
    float_anim = ('<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" '
                  'dur="5s" repeatCount="indefinite"/>')
    parts = [
        f'<g clip-path="url(#{clip})">',
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#071026"/>',
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#grid2)"/>',
        f'<ellipse cx="{cx + 30:.0f}" cy="{cy:.0f}" rx="210" ry="125" fill="url(#torvGlow)">'
        f'<animate attributeName="opacity" values=".8;1;.8" dur="4s" repeatCount="indefinite"/></ellipse>',
        f'<path d="M{x} {base}H{x + w}" stroke="{NEON}" stroke-opacity=".3"/>',
    ]
    wx = px + size + 14
    for i in range(4):
        r = 22 + i * 20
        parts.append(
            f'<path d="M{wx + r * .35:.1f} {cy - r * .8:.1f} A{r} {r} 0 0 1 {wx + r * .35:.1f} {cy + r * .8:.1f}" '
            f'stroke="{CYAN if i % 2 else NEON}" stroke-width="3" stroke-linecap="round" opacity=".2">'
            f'<animate attributeName="opacity" values=".15;1;.15" dur="2.2s" begin="{i * .25:.2f}s" repeatCount="indefinite"/></path>'
        )
    parts += [
        # reflexo no piso
        f'<g opacity=".4"><g>{float_anim.replace("0 -6", "0 6")}'
        f'<image x="{px}" y="{py}" width="{size}" height="{size}" xlink:href="{href}" '
        f'transform="translate(0 {2 * base}) scale(1 -1)"/></g></g>',
        f'<rect x="{x}" y="{base}" width="{w}" height="{y + h - base}" fill="url(#reflFade)"/>',
        f'<ellipse cx="{cx}" cy="{base - 2}" rx="{size * .42:.0f}" ry="7" fill="url(#plateShadow)">'
        f'<animate attributeName="rx" values="{size * .42:.0f};{size * .36:.0f};{size * .42:.0f}" dur="5s" repeatCount="indefinite"/></ellipse>',
        # placa
        f'<g>{float_anim}<image x="{px}" y="{py}" width="{size}" height="{size}" xlink:href="{href}"/></g>',
        "</g>",
    ]
    return "".join(parts)


def preview(d, x, y, w, h, image, url):
    """Imagem do site numa moldura de navegador."""
    data = base64.b64encode((ASSETS / image).read_bytes()).decode()
    cid = d.uid("clip")
    bar = 34
    d.define(f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>')
    return (
        f'<g clip-path="url(#{cid})">'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#071026"/>'
        f'<image x="{x}" y="{y + bar}" width="{w}" height="{h - bar}" preserveAspectRatio="xMidYMin slice" '
        f'xlink:href="data:image/jpeg;base64,{data}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{bar}" fill="#0B1430"/>'
        f'<circle cx="{x + 18}" cy="{y + 17}" r="4" fill="{BLUE}"/><circle cx="{x + 32}" cy="{y + 17}" r="4" fill="{NEON}"/>'
        f'<circle cx="{x + 46}" cy="{y + 17}" r="4" fill="{CYAN}"/>'
        f'<rect x="{x + 62}" y="{y + 8}" width="{w - 76}" height="18" rx="9" fill="#FFFFFF" fill-opacity=".06"/>'
        + icon("lock", x + 70, y + 11.5, 11, TEXT_2)
        + d.text(url, x + 86, y + 21, MONO, 11, TEXT_2)
        + f'<rect x="{x - 200}" y="{y}" width="120" height="{h}" fill="url(#glint)" transform="skewX(-14)">'
        f'<animate attributeName="x" values="{x - 300};{x - 300};{x + w + 200}" keyTimes="0;.75;1" dur="9s" repeatCount="indefinite"/></rect>'
        f'</g><rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="14" stroke="#FFFFFF" stroke-opacity=".1"/>'
    )


def project_card(index, p):
    H = 290
    d = Doc(W, H, f"Projeto: {p['name']}", p["desc"])
    brand_gradients(d)
    d.define(
        gradient("glint", [(0, "#fff", 0), (.5, "#fff", .12), (1, "#fff", 0)]),
        '<pattern id="grid2" width="24" height="24" patternUnits="userSpaceOnUse">'
        '<path d="M24 0H0V24" stroke="#4D8DFF" stroke-opacity=".08"/></pattern>',
        gradient("badgeFill", [(0, BLUE_2, .55), (1, NEON, .3)]),
        radial("cardGlow", [(0, BLUE_2, .35), (1, BLUE_2, 0)], cx=1, cy=0, r=.8),
    )
    d.add(d.frame(r=24, beam=index * 3))
    d.add(f'<rect x="1" y="1" width="998" height="288" rx="24" fill="url(#cardGlow)"/>')
    px, py, pw, ph = 24, 24, 384, 242
    if p["image"]:
        d.add(preview(d, px, py, pw, ph, p["image"], p["url_bar"]))
    else:
        d.add(nfc_visual(d, px, py, pw, ph))
    # coluna de texto
    x = 444
    d.add(d.gradient_text(f"{index:02d}", x, 58, "gBlueNeon", MONO_BOLD, 14))
    d.add(d.text(p["kicker"], x + 32, 58, MONO_MED, 12, TEXT_2, ls=3))
    d.add(d.text(p["name"], x, 100, SANS_BOLD, 29, TEXT))
    if p.get("badge"):
        bx = x + d.measure(p["name"], SANS_BOLD, 29) + 16
        bw = d.measure(p["badge"], MONO_BOLD, 11, 2) + 44
        d.add(f'<rect x="{fmt(bx)}" y="78" width="{fmt(bw)}" height="28" rx="14" fill="url(#badgeFill)" stroke="{CYAN}" stroke-opacity=".8">'
              f'<animate attributeName="stroke-opacity" values=".8;.3;.8" dur="2.6s" repeatCount="indefinite"/></rect>')
        d.add(icon("team", bx + 11, 84, 16, CYAN))
        d.add(d.text(p["badge"], bx + 33, 96, MONO_BOLD, 11, TEXT, ls=2))
    y = 134
    words = p["desc"].split()
    marked = set()
    if p.get("highlight"):  # trecho destacado em ciano e negrito
        phrase = p["highlight"].split()
        for i in range(len(words) - len(phrase) + 1):
            if words[i:i + len(phrase)] == phrase:
                marked = set(range(i, i + len(phrase)))
                break
    idx = 0
    for line in d.wrap(p["desc"], W - x - 36, SANS_REG, 15.5)[:4]:
        wx = x
        for word in line.split(" "):
            strong = idx in marked
            idx += 1
            font = SANS if strong else SANS_REG
            d.add(d.text(word, wx, y, font, 15.5, CYAN if strong else TEXT_2))
            wx += d.measure(word + " ", font, 15.5)
        y += 23
    cy = 212
    d.add(d.text(p["chips_label"], x, cy + 20, MONO, 11, "#6E86AD", ls=2))
    cx = x + d.measure(p["chips_label"], MONO, 11, 2) + 14
    for label in p["chips"]:
        svg, w = chip(d, cx, cy, label, strong=p["chips_label"] == "FOCO")
        d.add(svg)
        cx += w + 8
    kind, text = p["link"]
    color = TEXT_2 if kind == "lock" else "#7CC4FF"
    d.add(f'<path d="M{x} 256H{W - 36}" stroke="{LINE}"/>')
    d.add(icon(kind, x, 263, 14, CYAN if kind != "lock" else TEXT_2))
    d.add(d.text(text, x + 22, 275, MONO_MED, 13, color))
    save(d, f"projects/{p['slug']}.svg")


# ── 6. Botões ───────────────────────────────────────────────────────
def button(name, label, ico, primary=False):
    d = Doc(0, 46, label)
    w = round(d.measure(label, SANS, 15) + 70)
    d.w = w
    brand_gradients(d)
    d.define(gradient("btnFill", [(0, BLUE_2), (1, NEON)], x2=1, y2=1),
             gradient("btnEdge", [(0, BLUE, .9), (1, CYAN, .6)], x2=1, y2=1))
    fill = 'fill="url(#btnFill)"' if primary else f'fill="{BG}"'
    d.add(
        f'<rect x=".5" y=".5" width="{w - 1}" height="45" rx="23" {fill} stroke="url(#btnEdge)"/>',
        icon(ico, 20, 13, 20, TEXT if primary else CYAN),
        d.text(label, 50, 29, SANS, 15, TEXT),
    )
    save(d, f"buttons/{name}.svg")


# ── 7. Rodapé ───────────────────────────────────────────────────────
def footer():
    H = 190
    d = Doc(W, H, f"{NAME} · {TAGLINE}")
    brand_gradients(d)
    d.define(radial("fGlow", [(0, BLUE_2, .55), (1, BLUE_2, 0)]),
             '<clipPath id="fc"><rect width="1000" height="190" rx="24"/></clipPath>')
    waves = []
    for i in range(5):
        amp, yb = 12 + i * 4, 140 + i * 7
        path = (f"M-40 {yb} C 160 {yb - amp}, 300 {yb + amp}, 500 {yb} S 840 {yb - amp}, 1040 {yb}")
        waves.append(
            f'<path d="{path}" stroke="{[BLUE, NEON, CYAN, VIOLET, NEON][i]}" stroke-opacity="{.5 - i * .07:.2f}" '
            f'stroke-dasharray="6 10"><animate attributeName="stroke-dashoffset" values="0;-160" dur="{6 + i}s" repeatCount="indefinite"/></path>'
        )
    d.add(
        '<g clip-path="url(#fc)">',
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
        '<ellipse cx="500" cy="190" rx="480" ry="140" fill="url(#fGlow)"/>',
        *waves,
        "</g>",
        f'<rect x=".5" y=".5" width="999" height="189" rx="24" stroke="url(#gBlueNeon)" stroke-opacity=".5"/>',
        d.gradient_text(TAGLINE, 500, 74, "gBrand", SANS_BOLD, 30, "middle"),
        d.text(f"{NAME.upper()}  ·  {STUDENT}", 500, 106, MONO_MED, 12, TEXT_2, "middle", ls=4),
    )
    save(d, "footer.svg")


def main():
    print("Gerando assets:")
    header()
    divider()
    section_titles()
    terminal()
    stack()
    for i, p in enumerate(PROJECTS, 1):
        project_card(i, p)
    button("github", "GitHub", "github", primary=True)
    button("projetos", "Ver projetos", "code")
    button("site", "Visitar site", "globe", primary=True)
    button("codigo", "Ver código", "code")
    button("privado", "Códigos privados", "lock")
    # prontos para quando você quiser exibir outros contatos (veja o comentário no README)
    button("linkedin", "LinkedIn", "idcard")
    button("email", "E-mail", "mail")
    footer()


if __name__ == "__main__":
    main()
