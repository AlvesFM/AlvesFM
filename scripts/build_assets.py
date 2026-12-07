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
    BG, BLUE, CYAN, LINE, MAGENTA, MONO, MONO_BOLD, MONO_MED, PURPLE, PURPLE_DEEP, SANS, SANS_BLACK,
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
        "desc": "Projeto de tecnologia que envolve soluções com NFC e o "
                "desenvolvimento de uma plataforma digital.",
        "chips_label": "FOCO",
        "chips": ["NFC", "Plataforma digital"],
        "link": ("lock", "Repositório privado"),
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
                "os serviços e converter visitantes em contatos pelo WhatsApp.",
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
        gradient("gBrand", [(0, "#B9A4FF"), (.35, PURPLE), (.7, BLUE), (1, CYAN)]),
        gradient("gPurpleBlue", [(0, PURPLE), (1, BLUE)]),
        gradient("gLine", [(0, PURPLE, 0), (.2, PURPLE), (.6, BLUE), (.85, CYAN), (1, CYAN, 0)]),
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
        radial("orbP", [(0, PURPLE_DEEP, .75), (.55, PURPLE_DEEP, .18), (1, PURPLE_DEEP, 0)]),
        radial("orbB", [(0, BLUE, .5), (.6, BLUE, .1), (1, BLUE, 0)]),
        radial("orbC", [(0, CYAN, .35), (1, CYAN, 0)]),
        radial("core", [(0, "#FFFFFF"), (.25, "#C9B8FF"), (.6, PURPLE), (1, PURPLE_DEEP, 0)]),
        radial("gridFade", [(0, "#fff", 1), (.7, "#fff", .35), (1, "#fff", 0)], cx=.7, cy=.45, r=.75),
        '<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">'
        '<path d="M32 0H0V32" stroke="#8B8BFF" stroke-opacity=".09" stroke-width="1"/></pattern>',
        '<mask id="gridMask"><rect width="1000" height="360" fill="url(#gridFade)"/></mask>',
        '<clipPath id="card"><rect width="1000" height="360" rx="24"/></clipPath>',
        gradient("scan", [(0, CYAN, 0), (.5, CYAN, .5), (1, CYAN, 0)]),
        gradient("shine", [(0, "#fff", 0), (.5, "#fff", .85), (1, "#fff", 0)]),
        gradient("chipFill", [(0, PURPLE_DEEP, .75), (1, BLUE, .45)]),
        gradient("edge", [(0, PURPLE, .5), (.5, BLUE, .3), (1, CYAN, .5)], x2=1, y2=1, units=""),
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

    # Núcleo de IA: anéis, rede neural e partículas de sinal
    cx, cy = 800, 180
    core = [
        f'<circle cx="{cx}" cy="{cy}" r="168" stroke="{PURPLE}" stroke-opacity=".14"/>',
        f'<g><circle cx="{cx}" cy="{cy}" r="150" stroke="{PURPLE}" stroke-opacity=".45" stroke-dasharray="2 10"/>'
        f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="90s" repeatCount="indefinite"/></g>',
        f'<g><path d="M{cx - 128} {cy} A128 128 0 0 1 {cx} {cy - 128}" stroke="{CYAN}" stroke-width="2" stroke-linecap="round" stroke-opacity=".8"/>'
        f'<path d="M{cx + 128} {cy} A128 128 0 0 1 {cx} {cy + 128}" stroke="{BLUE}" stroke-width="2" stroke-linecap="round" stroke-opacity=".7"/>'
        f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="24s" repeatCount="indefinite"/></g>',
        f'<g><circle cx="{cx}" cy="{cy}" r="100" stroke="{BLUE}" stroke-opacity=".35" stroke-dasharray="26 8 4 8"/>'
        f'<animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="40s" repeatCount="indefinite"/></g>',
    ]

    rnd = random.Random(7)
    nodes = []
    for i in range(16):
        ang = i * 2.39996 + rnd.uniform(-.2, .2)          # espiral de ouro
        rad = 38 + 76 * math.sqrt((i + .5) / 16)
        nodes.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang) * .92))
    edges = set()
    for i, (x1, y1) in enumerate(nodes):
        near = sorted(range(len(nodes)), key=lambda j: (nodes[j][0] - x1) ** 2 + (nodes[j][1] - y1) ** 2)
        for j in near[1:4]:
            edges.add(tuple(sorted((i, j))))
    edges = sorted(edges)
    net = [f'<g stroke="url(#gPurpleBlue)" stroke-opacity=".55" stroke-width="1">']
    for i, j in edges:
        (x1, y1), (x2, y2) = nodes[i], nodes[j]
        net.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}"/>')
    for i in range(0, 16, 3):
        x1, y1 = nodes[i]
        net.append(f'<path d="M{x1:.1f} {y1:.1f}L{cx} {cy}" stroke-opacity=".3" stroke-dasharray="2 4"/>')
    net.append("</g>")
    for i, (x, y) in enumerate(nodes):
        color = MAGENTA if i in (7, 13) else (CYAN if i % 5 == 0 else (BLUE if i % 2 else PURPLE))
        r = 3.6 if i % 5 == 0 else 2.6
        net.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}">'
            f'<animate attributeName="opacity" values="1;.35;1" dur="{3 + (i % 4) * .7:.1f}s" '
            f'begin="{i * .23:.2f}s" repeatCount="indefinite"/></circle>'
        )
    # sinais que percorrem a rede
    for n, (i, j) in enumerate(edges[::4][:6]):
        (x1, y1), (x2, y2) = nodes[i], nodes[j]
        net.append(
            f'<circle r="2.2" fill="{CYAN}"><animateMotion path="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}L{cx} {cy}" '
            f'dur="{2.6 + n * .5:.1f}s" begin="{n * .7:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" dur="{2.6 + n * .5:.1f}s" begin="{n * .7:.1f}s" repeatCount="indefinite"/></circle>'
        )
    star = (f"M{cx} {cy - 22} C{cx + 3} {cy - 5} {cx + 5} {cy - 3} {cx + 22} {cy} "
            f"C{cx + 5} {cy + 3} {cx + 3} {cy + 5} {cx} {cy + 22} C{cx - 3} {cy + 5} {cx - 5} {cy + 3} {cx - 22} {cy} "
            f"C{cx - 5} {cy - 3} {cx - 3} {cy - 5} {cx} {cy - 22}z")
    net += [
        f'<circle cx="{cx}" cy="{cy}" r="46" fill="url(#core)" opacity=".55">'
        f'<animate attributeName="r" values="40;50;40" dur="4s" repeatCount="indefinite"/></circle>',
        f'<path d="{star}" fill="#F4F1FF"/>',
    ]

    # Texto
    x0 = 64
    shine = d.uid("m")
    d.define(
        f'<mask id="{shine}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
        + d.text(NAME, x0 - 3, 166, SANS_BLACK, NAME_SIZE, "#fff", ls=1) + "</mask>"
    )
    brand_w = d.measure(NAME, SANS_BLACK, NAME_SIZE, 1)
    text = [
        # destaque: estudante de ADS
        f'<rect x="{x0}" y="56" width="{fmt(d.measure(STUDENT, MONO_BOLD, 14, 4) + 50)}" height="34" rx="17" '
        f'fill="url(#chipFill)" stroke="{CYAN}" stroke-opacity=".7"/>',
        f'<circle cx="{x0 + 19}" cy="73" r="4.5" fill="{CYAN}"><animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/></circle>',
        d.text(STUDENT, x0 + 33, 78, MONO_BOLD, 14, TEXT, ls=4),
        # wordmark com reflexo passando
        f'<rect x="{x0 - 8}" y="92" width="{fmt(brand_w + 16)}" height="96" fill="url(#gBrand)" mask="url(#{shine})"/>',
        f'<g mask="url(#{shine})"><rect x="-160" y="92" width="140" height="96" fill="url(#shine)" opacity=".55" transform="skewX(-18)">'
        f'<animate attributeName="x" values="-200;-200;{fmt(brand_w + 200)}" keyTimes="0;.6;1" dur="7s" repeatCount="indefinite"/></rect></g>',
        # cargo
        f'<rect x="{x0}" y="190" width="3" height="50" rx="1.5" fill="url(#gPurpleBlue)"/>',
        d.text(ROLE, x0 + 18, 210, SANS, 23, TEXT),
        d.text(ROLE_2, x0 + 18, 236, SANS_REG, 17, TEXT_2),
    ]
    # frase de impacto digitada
    tag_x, tag_y = x0 + 24, 290
    cid, end = typing_clip(d, tag_x, tag_y, 22, TAGLINE, MONO_MED, 20, begin=1.0, cps=16)
    caret_x = tag_x + d.measure(TAGLINE, MONO_MED, 20) + 4
    text += [
        d.text(">", x0, tag_y, MONO_BOLD, 20, CYAN),
        f'<g clip-path="url(#{cid})">{d.text(TAGLINE, tag_x, tag_y, MONO_MED, 20, "#C9C2FF")}</g>',
        f'<rect x="{fmt(caret_x)}" y="{tag_y - 18}" width="10" height="22" fill="{CYAN}">'
        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.05s" repeatCount="indefinite"/></rect>',
    ]
    # rodapé tipo HUD
    hud_x = x0
    for i, word in enumerate(INTERESTS):
        if i:
            text.append(diamond(hud_x, 324.5, 2.5, PURPLE))
            hud_x += 14
        text.append(d.text(word, hud_x, 329, MONO, 11.5, TEXT_2, ls=3))
        hud_x += d.measure(word, MONO, 11.5, 3) + 14

    # cantos de HUD, linha de varredura e borda
    corners = []
    for (x, y, sx, sy) in [(20, 20, 1, 1), (980, 20, -1, 1), (20, H - 20, 1, -1), (980, H - 20, -1, -1)]:
        corners.append(f'<path d="M{x} {y + 18 * sy}V{y}H{x + 18 * sx}" stroke="{PURPLE}" stroke-width="1.5" stroke-opacity=".8"/>')
    scan = ('<rect x="0" y="-4" width="1000" height="2" fill="url(#scan)" opacity=".35">'
            '<animate attributeName="y" values="-10;370" dur="7s" repeatCount="indefinite"/></rect>')
    border = f'<rect x=".5" y=".5" width="999" height="{H - 1}" rx="24" stroke="url(#edge)"/>'

    zoom = f'<g transform="translate({cx} {cy}) scale(.8) translate({-cx} {-cy})">'
    d.add('<g clip-path="url(#card)">', *bg, zoom, *core, *net, "</g>", *text, *corners, scan, "</g>", border)
    save(d, "header.svg")


# ── 2. Separador e títulos de seção ─────────────────────────────────
def divider():
    d = Doc(W, 36, "Separador")
    brand_gradients(d)
    d.define(radial("dot", [(0, "#fff"), (.3, CYAN), (1, CYAN, 0)]))
    d.add(
        '<rect x="40" y="17.5" width="420" height="1" fill="url(#gLine)"/>',
        '<rect x="540" y="17.5" width="420" height="1" fill="url(#gLine)" transform="rotate(180 750 18)"/>',
        f'<g transform="rotate(45 500 18)"><rect x="492" y="10" width="16" height="16" stroke="{PURPLE}" stroke-opacity=".8"/></g>',
        diamond(500, 18, 4, CYAN),
        diamond(476, 18, 2.5, MAGENTA), diamond(524, 18, 2.5, BLUE),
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
        d.define(gradient("tail", [(0, PURPLE, .7), (.6, BLUE, .25), (1, BLUE, 0)]))
        label = f"// {code}"
        title_w = d.measure(title, SANS_BOLD, 34)
        line_x = 4 + title_w + 28
        d.add(
            d.gradient_text(num, 6, 40, "gPurpleBlue", MONO_BOLD, 22),
            d.text(label, 46, 40, MONO_MED, 14, TEXT_2, ls=3),
            d.text(title, 4, 84, SANS_BOLD, 34, TEXT),
            f'<rect x="{fmt(line_x)}" y="69.5" width="{fmt(W - 12 - line_x)}" height="1" fill="url(#tail)"/>',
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
    d.add(d.frame(r=20))
    # barra de título
    d.add(
        f'<path d="M1 54H999" stroke="{LINE}"/>',
        f'<circle cx="32" cy="27" r="6" fill="{PURPLE}"/><circle cx="52" cy="27" r="6" fill="{BLUE}"/>'
        f'<circle cx="72" cy="27" r="6" fill="{CYAN}"/>',
        d.text("felipe@portfolio: ~", 500, 32, MONO_MED, 14, TEXT_2, "middle", ls=1),
        d.text("zsh", 960, 32, MONO, 13, "#5F5E86", "end"),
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
                + d.text(prompt, x0, y, MONO_BOLD, size, PURPLE)
                + d.text(" ~ ", x0 + pw, y, MONO, size, BLUE)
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
                parts.append(d.text(folder, x, y, MONO_MED, size - 1, CYAN if i % 2 else "#9DB0FF"))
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
        gradient("tileFill", [(0, PURPLE_DEEP, .55), (1, BLUE, .35)], x2=1, y2=1),
        gradient("tileEdge", [(0, PURPLE, .9), (1, CYAN, .5)], x2=1, y2=1),
        radial("aiGlow", [(0, PURPLE_DEEP, .45), (1, PURPLE_DEEP, 0)], cx=.15, cy=0, r=.9),
    )
    # cartão de IA em destaque
    d.add(d.frame(0, 0, W, 214, r=22))
    d.add(f'<rect x="1" y="1" width="998" height="212" rx="22" fill="url(#aiGlow)"/>')
    d.add(
        diamond(34, 36, 4.5, CYAN),
        d.text("AI · COPILOTS", 48, 40.5, MONO_MED, 13, TEXT_2, ls=3),
        d.text("Inteligência Artificial", 966, 41, SANS, 15, "#8E8DB8", "end"),
    )
    tw, gap = (W - 64 - 3 * 18) / 4, 18
    for i, (key, name, vendor) in enumerate(AI_TOOLS):
        d.add(tool_tile(d, 32 + i * (tw + gap), 62, tw, 126, key, name, vendor, delay=i * 2.4, big=True))
    # três grupos
    cw, cg, top = (W - 2 * 20) / 3, 20, 232
    for gi, (label, tools) in enumerate(GROUPS):
        x = gi * (cw + cg)
        d.add(d.frame(x, top, cw, H - top, r=22))
        d.add(diamond(x + 30, top + 34, 4, BLUE if gi != 1 else PURPLE))
        d.add(d.text(label, x + 44, top + 39, MONO_MED, 12, TEXT_2, ls=2))
        iw = (cw - 48 - 14) / 2
        for ti, (key, name) in enumerate(tools):
            d.add(tool_tile(d, x + 24 + ti * (iw + 14), top + 56, iw, 132, key, name, delay=1.2 + gi * 2.4 + ti * .6))
    save(d, "stack.svg")


# ── 5. Projetos ─────────────────────────────────────────────────────
def chip(d, x, y, label, strong=False):
    w = d.measure(label, MONO_MED, 13) + 26
    fill = f'fill="{PURPLE_DEEP}" fill-opacity=".28"' if strong else 'fill="#FFFFFF" fill-opacity=".03"'
    return (f'<rect x="{fmt(x)}" y="{y}" width="{fmt(w)}" height="30" rx="15" {fill} stroke="{PURPLE}" stroke-opacity=".45"/>'
            + d.text(label, x + 13, y + 20, MONO_MED, 13, TEXT)), w


def nfc_visual(d, x, y, w, h):
    """Arte do Torvya: a plaquinha NFC oficial (master Universal) emitindo sinal."""
    size = 186
    px, py = x + 52, y + (h - size) / 2
    cx, cy = px + size / 2, py + size / 2
    data = base64.b64encode((ASSETS / "projects/torvya-placa.png").read_bytes()).decode()
    d.define(radial("torvGlow", [(0, BLUE, .55), (.5, PURPLE_DEEP, .25), (1, PURPLE_DEEP, 0)]))
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#0C0B22"/>',
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="url(#grid2)"/>',
        f'<ellipse cx="{cx + 20}" cy="{cy + 6}" rx="170" ry="110" fill="url(#torvGlow)"/>',
    ]
    wx = px + size + 18
    for i in range(4):
        r = 22 + i * 19
        parts.append(
            f'<path d="M{wx + r * .35:.1f} {cy - r * .8:.1f} A{r} {r} 0 0 1 {wx + r * .35:.1f} {cy + r * .8:.1f}" '
            f'stroke="{CYAN if i % 2 else PURPLE}" stroke-width="3" stroke-linecap="round" opacity=".2">'
            f'<animate attributeName="opacity" values=".15;1;.15" dur="2.2s" begin="{i * .25:.2f}s" repeatCount="indefinite"/></path>'
        )
    parts += [
        f'<g transform="rotate(-5 {cx:.1f} {cy:.1f})">'
        f'<rect x="{px + 6:.1f}" y="{py + 14:.1f}" width="{size - 12}" height="{size - 12}" rx="18" fill="#000" opacity=".45"/>'
        f'<image x="{px:.1f}" y="{py:.1f}" width="{size}" height="{size}" xlink:href="data:image/png;base64,{data}"/>'
        f'<animateTransform attributeName="transform" type="rotate" values="-5 {cx:.1f} {cy:.1f};-3 {cx:.1f} {cy:.1f};-5 {cx:.1f} {cy:.1f}" '
        f'dur="6s" repeatCount="indefinite"/></g>',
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
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#0C0B22"/>'
        f'<image x="{x}" y="{y + bar}" width="{w}" height="{h - bar}" preserveAspectRatio="xMidYMin slice" '
        f'xlink:href="data:image/jpeg;base64,{data}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{bar}" fill="#121130"/>'
        f'<circle cx="{x + 18}" cy="{y + 17}" r="4" fill="{PURPLE}"/><circle cx="{x + 32}" cy="{y + 17}" r="4" fill="{BLUE}"/>'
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
        '<path d="M24 0H0V24" stroke="#8B8BFF" stroke-opacity=".08"/></pattern>',
        radial("cardGlow", [(0, PURPLE_DEEP, .35), (1, PURPLE_DEEP, 0)], cx=1, cy=0, r=.8),
    )
    d.add(d.frame(r=24))
    d.add(f'<rect x="1" y="1" width="998" height="288" rx="24" fill="url(#cardGlow)"/>')
    px, py, pw, ph = 24, 24, 384, 242
    if p["image"]:
        d.add(preview(d, px, py, pw, ph, p["image"], p["url_bar"]))
    else:
        d.add(nfc_visual(d, px, py, pw, ph))
    # coluna de texto
    x = 444
    d.add(d.gradient_text(f"{index:02d}", x, 58, "gPurpleBlue", MONO_BOLD, 14))
    d.add(d.text(p["kicker"], x + 32, 58, MONO_MED, 12, TEXT_2, ls=3))
    d.add(d.text(p["name"], x, 100, SANS_BOLD, 29, TEXT))
    y = 134
    for line in d.wrap(p["desc"], W - x - 36, SANS_REG, 15.5)[:4]:
        d.add(d.text(line, x, y, SANS_REG, 15.5, TEXT_2))
        y += 23
    cy = 212
    d.add(d.text(p["chips_label"], x, cy + 20, MONO, 11, "#7C7BA6", ls=2))
    cx = x + d.measure(p["chips_label"], MONO, 11, 2) + 14
    for label in p["chips"]:
        svg, w = chip(d, cx, cy, label, strong=p["chips_label"] == "FOCO")
        d.add(svg)
        cx += w + 8
    kind, text = p["link"]
    color = TEXT_2 if kind == "lock" else "#9DB0FF"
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
    d.define(gradient("btnFill", [(0, PURPLE_DEEP), (1, BLUE)], x2=1, y2=1),
             gradient("btnEdge", [(0, PURPLE, .9), (1, CYAN, .6)], x2=1, y2=1))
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
    d.define(radial("fGlow", [(0, PURPLE_DEEP, .55), (1, PURPLE_DEEP, 0)]),
             '<clipPath id="fc"><rect width="1000" height="190" rx="24"/></clipPath>')
    waves = []
    for i in range(5):
        amp, yb = 12 + i * 4, 140 + i * 7
        path = (f"M-40 {yb} C 160 {yb - amp}, 300 {yb + amp}, 500 {yb} S 840 {yb - amp}, 1040 {yb}")
        waves.append(
            f'<path d="{path}" stroke="{[PURPLE, BLUE, CYAN, MAGENTA, BLUE][i]}" stroke-opacity="{.5 - i * .07:.2f}" '
            f'stroke-dasharray="6 10"><animate attributeName="stroke-dashoffset" values="0;-160" dur="{6 + i}s" repeatCount="indefinite"/></path>'
        )
    d.add(
        '<g clip-path="url(#fc)">',
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
        '<ellipse cx="500" cy="190" rx="480" ry="140" fill="url(#fGlow)"/>',
        *waves,
        "</g>",
        f'<rect x=".5" y=".5" width="999" height="189" rx="24" stroke="url(#gPurpleBlue)" stroke-opacity=".5"/>',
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
    # prontos para quando você quiser exibir outros contatos (veja o comentário no README)
    button("linkedin", "LinkedIn", "idcard")
    button("email", "E-mail", "mail")
    footer()


if __name__ == "__main__":
    main()
