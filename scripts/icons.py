"""Ícones do perfil (viewBox 24×24).

- Logotipos oficiais vêm de Simple Icons (CC0) e ficam em scripts/icons/*.svg.
- Ferramentas sem logotipo livre recebem um glifo próprio, desenhado no mesmo
  estilo, para não imitar marcas de terceiros.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _simple(name):
    svg = (ROOT / "icons" / f"{name}.svg").read_text(encoding="utf-8")
    return f'<path d="{re.search(r" d=\"([^\"]+)\"", svg).group(1)}"/>'


STROKE = 'fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'

ICONS = {
    "claude": _simple("claude"),
    "gemini": _simple("googlegemini"),
    "python": _simple("python"),
    "git": _simple("git"),
    "github": _simple("github"),
    # balão de conversa com uma faísca: assistente conversacional
    "chatgpt": (
        f'<path {STROKE} d="M5 4.5h14a2.5 2.5 0 0 1 2.5 2.5v8.5a2.5 2.5 0 0 1-2.5 2.5h-7.5L7 21.5V18H5'
        f'a2.5 2.5 0 0 1-2.5-2.5V7A2.5 2.5 0 0 1 5 4.5z"/>'
        '<path d="M12 7.2l1.05 2.6 2.6 1.05-2.6 1.05L12 14.5l-1.05-2.6-2.6-1.05 2.6-1.05z"/>'
    ),
    # duas pessoas: trabalho em conjunto
    "team": (
        f'<circle {STROKE} cx="9" cy="8.5" r="3.2"/><circle {STROKE} cx="16.5" cy="9.5" r="2.6"/>'
        f'<path {STROKE} d="M3 19.5c.7-3.2 3-5 6-5s5.3 1.8 6 5M15 14.6c2.8-.3 5 1.2 6 4.4"/>'
    ),
    # terminal com prompt: agente de código
    "codex": (
        f'<rect {STROKE} x="2.5" y="4" width="19" height="16" rx="3"/>'
        f'<path {STROKE} d="m7 9.5 3 2.5-3 2.5M12.5 15h4.5"/>'
    ),
    # órbita com seta subindo: "antigravidade"
    "antigravity": (
        f'<ellipse {STROKE} cx="12" cy="16.5" rx="9.5" ry="3.6"/>'
        f'<path {STROKE} d="M12 15.5V3.5M7.8 7.6 12 3.4l4.2 4.2"/>'
        '<circle cx="12" cy="16.5" r="1.6"/>'
    ),
    # banco de dados
    "sql": (
        f'<ellipse {STROKE} cx="12" cy="5.5" rx="7.5" ry="3"/>'
        f'<path {STROKE} d="M4.5 5.5v13c0 1.66 3.36 3 7.5 3s7.5-1.34 7.5-3v-13"/>'
        f'<path {STROKE} d="M4.5 12c0 1.66 3.36 3 7.5 3s7.5-1.34 7.5-3"/>'
    ),
    # barras de painel analítico
    "powerbi": (
        '<rect x="3.5" y="13" width="4.2" height="8" rx="1.3"/>'
        '<rect x="9.9" y="8" width="4.2" height="13" rx="1.3"/>'
        '<rect x="16.3" y="3" width="4.2" height="18" rx="1.3"/>'
    ),
    # planilha
    "excel": (
        f'<rect {STROKE} x="3" y="3.5" width="18" height="17" rx="2.5"/>'
        f'<path {STROKE} d="M3 9.2h18M3 14.8h18M9.2 3.5v17"/>'
    ),
    # ↗ link externo
    "external": f'<path {STROKE} d="M7 17 17 7M8.5 7H17v8.5"/>',
    # cadeado
    "lock": (
        f'<rect {STROKE} x="4.5" y="10.5" width="15" height="10.5" rx="2.5"/>'
        f'<path {STROKE} d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>'
    ),
    # código </>
    "code": f'<path {STROKE} d="m8.5 7-5 5 5 5M15.5 7l5 5-5 5M13.5 4.5l-3 15"/>',
    "mail": (
        f'<rect {STROKE} x="3" y="5" width="18" height="14" rx="2.5"/>'
        f'<path {STROKE} d="m3.8 6.5 8.2 6.2 8.2-6.2"/>'
    ),
    # crachá: perfil profissional
    "idcard": (
        f'<rect {STROKE} x="3" y="4.5" width="18" height="15" rx="2.5"/>'
        f'<circle {STROKE} cx="9" cy="10.5" r="2.3"/>'
        f'<path {STROKE} d="M5.8 16.2c.6-1.6 1.8-2.4 3.2-2.4s2.6.8 3.2 2.4M14.5 9.5h3.5M14.5 13h3.5"/>'
    ),
    "globe": (
        f'<circle {STROKE} cx="12" cy="12" r="9"/>'
        f'<path {STROKE} d="M3 12h18M12 3c2.6 2.5 3.9 5.5 3.9 9s-1.3 6.5-3.9 9c-2.6-2.5-3.9-5.5-3.9-9S9.4 5.5 12 3z"/>'
    ),
    # certificações (glifos próprios, sem logotipos das instituições)
    "shield": (
        f'<path {STROKE} d="M12 3 5 6v5.5c0 4.3 2.9 8 7 9.5 4.1-1.5 7-5.2 7-9.5V6l-7-3z"/>'
        f'<path {STROKE} d="m9 12 2.2 2.2L15.5 10"/>'
    ),
    "spark": (
        f'<path {STROKE} d="m11 3.5 1.9 5.1 5.1 1.9-5.1 1.9L11 17.5l-1.9-5.1L4 10.5l5.1-1.9L11 3.5z"/>'
        f'<path {STROKE} d="m18.5 15 .8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8.8-2z"/>'
    ),
    "prompt": (
        f'<path {STROKE} d="M4 5h16v11H9.5L4 20.5V5z"/>'
        f'<path {STROKE} d="m8 8.5 2.2 2L8 12.5M12.5 12.5H16"/>'
    ),
    "check": f'<path {STROKE} d="m5 12.5 4.5 4.5L19 7.5"/>',
}


def icon(name, x, y, size, color, attrs=""):
    """Ícone posicionado em (x, y) com o tamanho e a cor dados."""
    k = size / 24
    return (
        f'<g transform="translate({x} {y}) scale({k:.4f})" fill="{color}" color="{color}" {attrs}>'
        f"{ICONS[name]}</g>"
    )
