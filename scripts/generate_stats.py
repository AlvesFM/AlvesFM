"""Gera os cartões de estatísticas do perfil com dados reais da API do GitHub.

Roda no GitHub Actions (.github/workflows/stats.yml) uma vez por dia e grava:
    assets/generated/stats.svg          resumo + sequência (streak)
    assets/generated/contributions.svg  gráfico de contribuições (12 meses)
    assets/generated/languages.svg      linguagens mais usadas nos repositórios públicos

Nenhum serviço de terceiros: só a API oficial do GitHub.

Uso local:
    GITHUB_TOKEN=... GH_USER=AlvesFM python scripts/generate_stats.py
    python scripts/generate_stats.py --placeholder   # cartões "aguardando sincronização"
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

from svgkit import (
    BG, BLUE, CYAN, LINE, MAGENTA, MONO, MONO_BOLD, MONO_MED, PURPLE, PURPLE_DEEP, SANS, SANS_BOLD,
    SANS_REG, TEXT, TEXT_2, Doc, fmt, gradient, radial,
)

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "assets" / "generated"
W = 1000
LANG_COLORS = [PURPLE, BLUE, CYAN, "#C4B5FD", PURPLE_DEEP, "#7DD3FC"]
HEAT = ["#16153A", "#2E1C78", PURPLE_DEEP, PURPLE, CYAN]
MONTHS = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""


# ── Dados ───────────────────────────────────────────────────────────
def fetch(login, token):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "alvesfm-profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors"):
        raise SystemExit(f"Erro da API do GitHub: {payload['errors']}")
    return payload["data"]["user"]


def summarize(user, login):
    cal = user["contributionsCollection"]["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    langs = {}
    for repo in user["repositories"]["nodes"]:
        if repo["name"].lower() == login.lower():
            continue  # o próprio repositório do perfil (scripts deste gerador) não conta
        for edge in repo["languages"]["edges"]:
            langs[edge["node"]["name"]] = langs.get(edge["node"]["name"], 0) + edge["size"]
    return {
        "total": cal["totalContributions"],
        "commits": user["contributionsCollection"]["totalCommitContributions"],
        "prs": user["contributionsCollection"]["totalPullRequestContributions"],
        "repos": user["repositories"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in user["repositories"]["nodes"]),
        "days": days,
        "langs": langs,
        **streaks(days),
    }


def streaks(days):
    """Sequência atual (hoje sem contribuição ainda não quebra) e maior sequência."""
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] else 0
        longest = max(longest, run)
    current = 0
    rev = list(reversed(days))
    if rev and not rev[0]["contributionCount"]:
        rev = rev[1:]
    for d in rev:
        if not d["contributionCount"]:
            break
        current += 1
    return {"current": current, "longest": longest}


# ── Desenho ─────────────────────────────────────────────────────────
def base(d):
    d.define(
        gradient("gNum", [(0, "#C9B8FF"), (.5, PURPLE), (1, BLUE)], x2=1, y2=1),
        gradient("gPurpleBlue", [(0, PURPLE), (1, BLUE)]),
        radial("glow", [(0, PURPLE_DEEP, .35), (1, PURPLE_DEEP, 0)], cx=.0, cy=0, r=1),
    )
    d.add(d.frame(r=22))
    d.add(f'<rect x="1" y="1" width="{d.w - 2}" height="{d.h - 2}" rx="22" fill="url(#glow)"/>')


def card_title(d, label, right=""):
    d.add(f'<path d="M36 34 41 39 36 44 31 39z" fill="{CYAN}"/>')
    d.add(d.text(label, 52, 44, MONO_MED, 13, TEXT_2, ls=3))
    if right:
        d.add(d.text(right, W - 36, 44, MONO, 12, "#6F6E98", "end"))


def stamp(now):
    return f"ATUALIZADO {now:%d/%m/%Y}"


def stats_card(s, now):
    d = Doc(W, 196, "Estatísticas do GitHub de Felipe Alves",
            f"{s['total']} contribuições em 12 meses, sequência atual de {s['current']} dias, "
            f"maior sequência de {s['longest']} dias, {s['repos']} repositórios públicos.")
    base(d)
    card_title(d, "GITHUB STATS · ÚLTIMOS 12 MESES", stamp(now))
    kpis = [
        (f"{s['total']:,}".replace(",", "."), "contribuições"),
        (f"{s['current']}", "dias · sequência atual"),
        (f"{s['longest']}", "dias · maior sequência"),
        (f"{s['repos']}", "repositórios públicos"),
    ]
    tw, gap = (W - 64 - 3 * 16) / 4, 16
    for i, (value, label) in enumerate(kpis):
        x = 32 + i * (tw + gap)
        d.add(f'<rect x="{fmt(x)}" y="64" width="{fmt(tw)}" height="104" rx="16" fill="#FFFFFF" '
              f'fill-opacity=".025" stroke="#FFFFFF" stroke-opacity=".07"/>')
        d.add(d.gradient_text(value, x + 22, 122, "gNum", SANS_BOLD, 40))
        d.add(d.text(label.upper(), x + 22, 152, MONO, 10.5, TEXT_2, ls=1.5))
        if i == 1 and s["current"]:
            d.add(f'<circle cx="{fmt(x + tw - 24)}" cy="84" r="4" fill="{MAGENTA}">'
                  f'<animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>')
    return d


def contributions_card(s, now):
    weeks = [s["days"][i:i + 7] for i in range(0, len(s["days"]), 7)]
    cell, gap = 13.6, 3.6
    gx, gy = 40, 96
    H = gy + 7 * (cell + gap) + 64
    d = Doc(W, round(H), "Gráfico de contribuições de Felipe Alves",
            f"{s['total']} contribuições públicas nos últimos 12 meses.")
    base(d)
    card_title(d, "CONTRIBUTION GRAPH", f"{s['total']} CONTRIBUIÇÕES · {stamp(now)}")
    peak = max([day["contributionCount"] for day in s["days"]] + [1])
    last_month = None
    cells = []
    for wi, week in enumerate(weeks):
        x = gx + wi * (cell + gap)
        first = dt.date.fromisoformat(week[0]["date"])
        if first.month != last_month and first.day <= 7 and wi < len(weeks) - 2:
            d.add(d.text(MONTHS[first.month - 1], x, gy - 14, MONO, 11, "#6F6E98", ls=1))
            last_month = first.month
        for di, day in enumerate(week):
            n = day["contributionCount"]
            lvl = 0 if n == 0 else min(4, 1 + int(3 * n / peak))
            cells.append(f'<rect x="{fmt(x)}" y="{fmt(gy + di * (cell + gap))}" width="{cell}" height="{cell}" '
                         f'rx="3" fill="{HEAT[lvl]}"/>')
    d.add(*cells)
    # brilho que percorre o gráfico
    d.define(gradient("sweep", [(0, CYAN, 0), (.5, CYAN, .18), (1, CYAN, 0)]))
    d.add(f'<rect x="0" y="{gy - 4}" width="90" height="{fmt(7 * (cell + gap) + 4)}" fill="url(#sweep)">'
          f'<animate attributeName="x" values="-120;-120;{W}" keyTimes="0;.55;1" dur="8s" repeatCount="indefinite"/></rect>')
    # legenda
    ly = round(H) - 30
    d.add(d.text("MENOS", W - 230, ly + 10, MONO, 11, "#6F6E98", ls=1))
    for i, c in enumerate(HEAT):
        d.add(f'<rect x="{W - 178 + i * 20}" y="{ly}" width="13.6" height="13.6" rx="3" fill="{c}"/>')
    d.add(d.text("MAIS", W - 72, ly + 10, MONO, 11, "#6F6E98", ls=1))
    d.add(d.text(f"{s['commits']} commits · {s['prs']} pull requests", gx, ly + 10, MONO, 12, TEXT_2))
    return d


def languages_card(s, now):
    total = sum(s["langs"].values()) or 1
    top = sorted(s["langs"].items(), key=lambda kv: -kv[1])[:6]
    rows = (len(top) + 2) // 3
    H = 150 + rows * 34
    d = Doc(W, H, "Linguagens mais usadas por Felipe Alves",
            ", ".join(f"{n} {v / total:.1%}" for n, v in top) or "Sem dados de linguagem.")
    base(d)
    card_title(d, "TOP LANGUAGES · REPOSITÓRIOS PÚBLICOS", stamp(now))
    bx, by, bw, bh = 36, 76, W - 72, 14
    cid = d.uid("bar")
    d.define(f'<clipPath id="{cid}"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="7"/></clipPath>')
    seg, x = [f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#16153A"/>'], bx
    for i, (name, size) in enumerate(top):
        w = bw * size / total
        seg.append(f'<rect x="{fmt(x)}" y="{by}" width="{fmt(w + .5)}" height="{bh}" fill="{LANG_COLORS[i]}">'
                   f'<animate attributeName="width" values="0;{fmt(w + .5)}" dur="1.2s" fill="freeze"/></rect>')
        x += w
    d.add(f'<g clip-path="url(#{cid})">', *seg, "</g>")
    for i, (name, size) in enumerate(top):
        col, row = i % 3, i // 3
        lx, ly = 36 + col * ((W - 72) / 3), 132 + row * 34
        d.add(f'<rect x="{fmt(lx)}" y="{ly - 11}" width="12" height="12" rx="3" fill="{LANG_COLORS[i]}"/>')
        d.add(d.text(name, lx + 22, ly, SANS, 16, TEXT))
        d.add(d.text(f"{size / total:.1%}".replace(".", ","), lx + 30 + d.measure(name, SANS, 16), ly, MONO, 14, TEXT_2))
    if not top:
        d.add(d.text("Nenhuma linguagem encontrada nos repositórios públicos.", 36, 140, SANS_REG, 16, TEXT_2))
    return d


def placeholder(name, title, h):
    d = Doc(W, h, title, "Aguardando a primeira sincronização com o GitHub.")
    base(d)
    card_title(d, title.upper())
    d.add(d.text("Sincronizando com o GitHub…", W / 2, h / 2 + 14, SANS, 20, TEXT_2, "middle"))
    d.add(d.text("os dados aparecem após a primeira execução do GitHub Actions", W / 2, h / 2 + 44,
                 MONO, 12, "#6F6E98", "middle"))
    d.save(OUT / name)


def main():
    if "--placeholder" in sys.argv:
        placeholder("stats.svg", "GitHub Stats", 196)
        placeholder("contributions.svg", "Contribution Graph", 280)
        placeholder("languages.svg", "Top Languages", 184)
        print("placeholders gerados")
        return
    if "--demo" in sys.argv:  # só para pré-visualizar o layout localmente; nunca é publicado
        s = json.loads(Path(sys.argv[sys.argv.index("--demo") + 1]).read_text())
        s.update(streaks(s["days"]))
        out = Path(sys.argv[sys.argv.index("--demo") + 2])
    else:
        token = os.environ.get("GITHUB_TOKEN")
        login = os.environ.get("GH_USER", "AlvesFM")
        if not token:
            raise SystemExit("Defina GITHUB_TOKEN.")
        s = summarize(fetch(login, token), login)
        out = OUT
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3)))  # horário de Brasília
    for name, doc in [("stats.svg", stats_card(s, now)), ("contributions.svg", contributions_card(s, now)),
                      ("languages.svg", languages_card(s, now))]:
        doc.save(out / name)
        print(f"ok: {name}")


if __name__ == "__main__":
    main()
