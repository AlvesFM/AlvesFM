"""Gera todos os SVGs fixos do perfil em assets/.

    python scripts/build_assets.py

Para mudar textos, projetos ou ferramentas, edite as constantes logo abaixo
e rode o comando de novo. As estatísticas ficam em generate_stats.py.
"""
import base64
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

# Certificações escolhidas entre as que o Felipe enviou (as de maior peso).
# Dados copiados dos certificados; o badge da IBM é verificável no Credly.
CERTS = [
    dict(key="shield", issuer="IBM SKILLSBUILD", title=["Cybersecurity", "Fundamentals"],
         meta="BADGE DIGITAL", date="DEZ 2026", verified=True),
    dict(key="lock", issuer="CISCO NETWORKING ACADEMY", title=["Introduction to", "Cybersecurity"],
         meta="BADGE DIGITAL", date="DEZ 2026", verified=True),
    dict(key="spark", issuer="FUNDAÇÃO BRADESCO · MICROSOFT", title=["Fluência em", "Inteligência Artificial"],
         meta="CURSO · 4 H", date="DEZ 2026"),
    dict(key="prompt", issuer="IBM SKILLSBUILD", title=["Generating Effective", "Prompts for AI"],
         meta="CURSO · 4 H 40 MIN", date="DEZ 2026"),
]
CREDLY_URL = "https://www.credly.com/badges/351bf0d4-d564-41b2-a973-027ce0169945"
CREDLY_CISCO_URL = "https://www.credly.com/badges/96727d08-140d-44b3-830a-d564e17bc86f"

PROJECTS = [
    {
        "slug": "portfolio",
        "kicker": "PORTFÓLIO PESSOAL",
        "name": "Portfólio Felipe Alves",
        "desc": "Meu site pessoal: estudos de caso dos sites publicados, como construo com IA, "
                "ferramentas e certificações, com um globo 3D interativo no topo.",
        "chips_label": "STACK",
        "chips": ["Next.js", "React Three Fiber", "Vercel"],
        "link": ("external", "felipemralves.com.br"),
        "url_bar": "felipemralves.com.br",
        "image": "projects/portfolio.jpg",
    },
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
    ("04", "CREDENTIALS", "Certificações", "certificacoes"),
    ("05", "ACTIVITY", "Estatísticas no GitHub", "estatisticas"),
    ("06", "CONNECT", "Vamos conversar", "contato"),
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
# O topo do README é um cartão só, de 1000×360, mostrado em duas imagens lado a lado:
# o cabeçalho (x 0–600, SVG) e o globo 3D (x 600–1000, assets/globe.avif, montado por
# scripts/globe/compose.py). Fundo, grade e borda são desenhados nas coordenadas do
# cartão inteiro e cada imagem mostra a sua fatia, para não aparecer emenda no meio.
CARD_W, CARD_H, HEADER_W = 1000, 360, 600
GLOBE_CENTER = (800, 186)


def card_defs():
    return [
        radial("cOrbP", [(0, BLUE_2, .55), (.55, BLUE_2, .14), (1, BLUE_2, 0)]),
        radial("cOrbB", [(0, NEON, .45), (.6, NEON, .1), (1, NEON, 0)]),
        radial("cHalo", [(0, BLUE_2, .42), (.55, BLUE_2, .12), (1, BLUE_2, 0)]),
        radial("cCyan", [(0, CYAN, .22), (1, CYAN, 0)]),
        radial("cViolet", [(0, VIOLET, .12), (1, VIOLET, 0)]),
        radial("cGridFade", [(0, "#fff", 1), (.7, "#fff", .35), (1, "#fff", 0)], cx=.55, cy=.45, r=.62),
        '<pattern id="cGrid" width="32" height="32" patternUnits="userSpaceOnUse">'
        '<path d="M32 0H0V32" stroke="#4D8DFF" stroke-opacity=".09" stroke-width="1"/></pattern>',
        f'<mask id="cGridMask"><rect width="{CARD_W}" height="{CARD_H}" fill="url(#cGridFade)"/></mask>',
        gradient("cEdge", [(0, BLUE, .5), (.5, NEON, .3), (1, CYAN, .5)], x2=1, y2=1),
    ]


def card_background(x0):
    """Fundo do cartão inteiro, deslocado para a fatia que começa em x0."""
    gx, gy = GLOBE_CENTER
    return (f'<g transform="translate({-x0} 0)">'
            f'<rect width="{CARD_W}" height="{CARD_H}" rx="24" fill="{BG}"/>'
            '<ellipse cx="230" cy="70" rx="420" ry="300" fill="url(#cOrbP)"/>'
            '<ellipse cx="520" cy="330" rx="300" ry="200" fill="url(#cOrbB)"/>'
            f'<ellipse cx="{gx}" cy="{gy}" rx="230" ry="200" fill="url(#cHalo)"/>'
            '<ellipse cx="980" cy="20" rx="150" ry="110" fill="url(#cCyan)"/>'
            '<ellipse cx="640" cy="350" rx="190" ry="120" fill="url(#cViolet)"/>'
            f'<rect width="{CARD_W}" height="{CARD_H}" fill="url(#cGrid)" mask="url(#cGridMask)"/>'
            '</g>')


def card_clip(x0):
    return f'<clipPath id="card"><rect x="{-x0}" width="{CARD_W}" height="{CARD_H}" rx="24"/></clipPath>'


def card_border(x0):
    return (f'<rect x="{.5 - x0}" y=".5" width="{CARD_W - 1}" height="{CARD_H - 1}" rx="24" '
            'stroke="url(#cEdge)"/>')


def card_corners(xs):
    """Cantos de HUD só nos quatro cantos de fora do cartão."""
    out = []
    for x, sx in xs:
        for y, sy in [(20, 1), (CARD_H - 20, -1)]:
            out.append(f'<path d="M{x} {y + 18 * sy}V{y}H{x + 18 * sx}" stroke="{BLUE}" stroke-width="1.5" stroke-opacity=".8"/>')
    return out


def header():
    """Metade de texto do cartão do topo (x 0–600). A outra metade é o globo 3D."""
    H, HW = CARD_H, HEADER_W
    d = Doc(HW, H, NAME, f"Systems Analysis and Development Student. {ROLE} | {ROLE_2}. {TAGLINE}")
    brand_gradients(d)
    d.define(
        *card_defs(),
        card_clip(0),
        gradient("scan", [(0, CYAN, 0), (.5, CYAN, .5), (1, CYAN, 0)]),
        gradient("shine", [(0, "#fff", 0), (.5, "#fff", .85), (1, "#fff", 0)]),
    )
    bg = [card_background(0)]

    # Texto
    x0 = 64
    brand_w = d.measure(NAME, SANS_BLACK, NAME_SIZE, 1)
    text = [
        # destaque: estudante de ADS (sem bolha: só o ponto e o texto)
        f'<circle cx="{x0 + 4.5}" cy="73" r="4.5" fill="{CYAN}"><animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/></circle>',
        d.text(STUDENT, x0 + 19, 78, MONO_BOLD, 14, TEXT, ls=3),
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

    # cantos de HUD (os da direita ficam no globo), linha de varredura e borda
    corners = card_corners([(20, 1)])
    scan = (f'<rect x="0" y="-4" width="{HW}" height="2" fill="url(#scan)" opacity=".35">'
            '<animate attributeName="y" values="-10;370" dur="7s" repeatCount="indefinite"/></rect>')
    border = card_border(0)

    d.add('<g clip-path="url(#card)">', *bg, *text, *corners, scan, "</g>", border)
    save(d, "header.svg")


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


# ── 6. Certificações ───────────────────────────────────────────────
def certifications():
    CH, GAP, COLS = 230, 20, 2
    rows = (len(CERTS) + COLS - 1) // COLS
    H = rows * CH + (rows - 1) * GAP
    d = Doc(W, H, "Certificações de Felipe Alves",
            "Cybersecurity Fundamentals, badge digital da IBM SkillsBuild verificado no Credly. "
            "Introduction to Cybersecurity, badge digital da Cisco Networking Academy verificado no Credly. "
            "Fluência em Inteligência Artificial, Fundação Bradesco e Microsoft, 4 horas. "
            "Generating Effective Prompts for AI, IBM SkillsBuild, 4 horas e 40 minutos. Todas de dezembro de 2026.")
    brand_gradients(d)
    d.define(
        gradient("tileFill", [(0, BLUE_2, .55), (1, NEON, .35)], x2=1, y2=1),
        gradient("tileEdge", [(0, BLUE, .9), (1, CYAN, .5)], x2=1, y2=1),
        radial("certGlow", [(0, BLUE_2, .4), (1, BLUE_2, 0)], cx=.1, cy=0, r=.9),
        gradient("rule", [(0, BLUE, .5), (1, BLUE, 0)]),
    )
    cw = (W - (COLS - 1) * GAP) / COLS
    for i, c in enumerate(CERTS):
        x, y0 = (i % COLS) * (cw + GAP), (i // COLS) * (CH + GAP)
        d.add(f'<g transform="translate(0 {y0})">')
        d.add(d.frame(x, 0, cw, CH, r=22, beam=3 if c.get("verified") else 0))
        if c.get("verified"):
            d.add(f'<rect x="{fmt(x + 1)}" y="1" width="{fmt(cw - 2)}" height="{CH - 2}" rx="22" fill="url(#certGlow)"/>')
            label = "VERIFICADO"
            pw = d.measure(label, MONO_BOLD, 10.5, 2) + 40
            px = x + cw - 24 - pw
            d.add(f'<rect x="{fmt(px)}" y="31" width="{fmt(pw)}" height="26" rx="13" fill="{BLUE_2}" fill-opacity=".3" '
                  f'stroke="{CYAN}" stroke-opacity=".55"/>',
                  icon("check", px + 11, 37, 14, CYAN),
                  d.text(label, px + 30, 48.5, MONO_BOLD, 10.5, TEXT, ls=2))
        d.add(f'<rect x="{fmt(x + 24)}" y="24" width="44" height="44" rx="14" fill="url(#tileFill)" stroke="url(#tileEdge)"/>',
              icon(c["key"], x + 34, 34, 24, TEXT),
              d.text(c["issuer"], x + 24, 98, MONO_MED, 11, TEXT_2, ls=2),
              d.text(c["title"][0], x + 24, 128, SANS, 21, TEXT),
              d.text(c["title"][1], x + 24, 155, SANS, 21, TEXT),
              f'<rect x="{fmt(x + 24)}" y="174" width="{fmt(cw - 48)}" height="1" fill="url(#rule)"/>',
              diamond(x + 28, 200, 3, CYAN if c.get("verified") else NEON),
              d.text(c["meta"], x + 40, 204.5, MONO_MED, 11, TEXT_2, ls=1.6),
              d.text(c["date"], x + cw - 24, 204.5, MONO_MED, 11, "#7F97BD", "end", ls=1.6))
        d.add("</g>")
    save(d, "certificacoes.svg")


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
    button("linkedin", "LinkedIn", "idcard", primary=True)
    button("email", "E-mail", "mail")
    certifications()
    button("credly", "Verificar badge da IBM", "external")
    button("credly-cisco", "Verificar badge da Cisco", "external")
    footer()


if __name__ == "__main__":
    main()
