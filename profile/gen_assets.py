"""Gera os SVGs do perfil a partir dos tokens de theme.py.

Uso:  python3 profile/gen_assets.py     (escreve tudo dentro de profile/)
"""
from pathlib import Path

from theme import (BG, BLUE, BORDER, CODE_BG, FAINT, MUTED, PANEL, PANEL2, SANS, TEAL, TEXT, WARN,
                   card, chip, esc, svg, text, wrap)

OUT = Path(__file__).parent


def save(name: str, content: str) -> None:
    (OUT / name).write_text(content, encoding="utf-8")


# ================================================================== header
def header() -> None:
    W, H = 1200, 340
    phrases = [
        "construindo APIs REST em C# e .NET Core",
        "liderando times e produtos de ponta a ponta",
        "contribuindo com open source no Phonebox",
        "orquestrando agentes de IA com Claude Code",
    ]
    slot = 3.6
    total = slot * len(phrases)
    typer = []
    for i, p in enumerate(phrases):
        a = i * slot / total
        b = (i * slot + 1.3) / total
        c = (i * slot + slot - 0.35) / total
        d = (i * slot + slot) / total
        wfull = len(p) * 11.6 + 6
        kt = sorted({0.0, a, b, c, d, 1.0})
        # largura cresce entre a e b, mantém entre b e c, some entre c e d
        w_vals = [0 if (k <= a or k >= d) else (round(wfull, 1) if (b <= k <= c) else 0) for k in kt]
        kts = ";".join(f"{k:.4f}" for k in kt)
        wv = ";".join(str(v) for v in w_vals)
        cx = ";".join(str(round(96 + v, 1)) for v in w_vals)
        typer.append(
            f'<clipPath id="c{i}"><rect x="96" y="226" height="34" width="0">'
            f'<animate attributeName="width" dur="{total}s" repeatCount="indefinite" '
            f'keyTimes="{kts}" values="{wv}"/></rect></clipPath>'
            f'<g clip-path="url(#c{i})">'
            + text(96, 252, p, 19, TEAL, 500, True)
            + "</g>"
            f'<rect y="230" width="2" height="26" fill="{TEAL}">'
            f'<animate attributeName="x" dur="{total}s" repeatCount="indefinite" keyTimes="{kts}" values="{cx}"/>'
            f'<animate attributeName="opacity" dur="0.9s" repeatCount="indefinite" values="1;0;1"/></rect>'
        )

    grid = "".join(
        f'<path d="M{x} 0V{H}" stroke="{BORDER}" stroke-opacity=".35"/>' for x in range(0, W, 60)
    ) + "".join(
        f'<path d="M0 {y}H{W}" stroke="{BORDER}" stroke-opacity=".35"/>' for y in range(0, H, 60)
    )
    body = (
        f'<rect width="{W}" height="{H}" rx="18" fill="{BG}"/>'
        f'<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
        f'<g clip-path="url(#r)">{grid}'
        f'<circle cx="1080" cy="40" r="180" fill="{BLUE}" fill-opacity=".10"/>'
        f'<circle cx="140" cy="330" r="160" fill="{TEAL}" fill-opacity=".08"/></g>'
        f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{BORDER}"/>'
        f'<rect x="96" y="64" width="64" height="64" rx="16" fill="{CODE_BG}" stroke="{TEAL}" stroke-opacity=".6"/>'
        + text(128, 108, "MG", 28, TEAL, 800, True, "middle")
        + text(180, 98, "Marco Guelfi", 46, TEXT, 800)
        + text(182, 128, "Analista de Sistemas · Tech Lead · Desenvolvedor Full Stack Sênior", 18, MUTED, 500)
        + text(96, 188, "C#  ·  .NET  ·  Java  ·  35+ anos de TI  ·  disponibilidade imediata", 14, FAINT, 600, True)
        + "".join(typer)
        + f'<rect x="96" y="300" width="1008" height="3" rx="1.5" fill="url(#g)"/>'
    )
    save("header.svg", svg(W, H, body, "Marco Guelfi — Tech Lead e Desenvolvedor Full Stack Sênior",
                           "Banner com frases animadas: APIs REST em C# e .NET Core, liderança técnica, open source no Phonebox e agentes de IA com Claude Code"))


# ================================================================== títulos de seção
def section_title(slug: str, num: str, label: str) -> None:
    W, H = 880, 56
    body = (
        text(0, 38, num, 22, TEAL, 800, True)
        + text(44, 38, "/", 22, FAINT, 400, True)
        + text(66, 38, label, 24, TEXT, 700)
        + f'<rect x="0" y="50" width="{W}" height="2" rx="1" fill="{BORDER}"/>'
        + f'<rect x="0" y="50" width="120" height="2" rx="1" fill="url(#g)"/>'
    )
    save(f"title-{slug}.svg", svg(W, H, body, f"{num} / {label}"))


# ================================================================== sobre
def about() -> None:
    W, H = 880, 250
    lines = wrap(
        "+35 anos transformando necessidades de negócio em software, do MS-DOS à era da IA. "
        "Back-end robusto em C#/.NET Core e Java, integrações corporativas, liderança técnica e visão de produto "
        "como Product Owner.", 78)
    body = card(W, H)
    for i, l in enumerate(lines):
        body += text(32, 56 + i * 28, l, 18, TEXT, 500)
    tiles = [("35+", "anos em TI"), ("4", "PRs mesclados no Phonebox"), ("17k+", "estrelas no Phonebox"), ("Imediata", "disponibilidade")]
    tw, gap = 195, 16
    for i, (big, small) in enumerate(tiles):
        x = 32 + i * (tw + gap)
        body += (f'<rect x="{x}" y="150" width="{tw}" height="76" rx="12" fill="{PANEL2}" stroke="{BORDER}"/>'
                 + text(x + 16, 186, big, 26, TEAL, 800, True)
                 + text(x + 16, 210, small, 13, MUTED, 500))
    save("about-card.svg", svg(W, H, body, "Sobre Marco Guelfi",
                               "35 anos de TI, back-end C#/.NET e Java, liderança técnica e visão de produto. 4 PRs mesclados no Phonebox, que tem mais de 17 mil estrelas. Disponibilidade imediata."))


# ================================================================== experiência
def experience() -> None:
    W = 880
    rows = [
        ("Abr/2026 — atual", "Desenvolvedor Sênior C# / .NET / Java", "Xipptech / Xipp Benefícios", "MeuRH360 (C#/.NET Core) · RH Protegido e EU Protegido (Java)"),
        ("Mar/2022 — atual", "Product Owner", "Mobicard", "Cartões de visita digitais, em produção · PHP, Laravel, Oracle Cloud"),
        ("Ago/2025 — Mar/2026", "Analista de Sistemas", "EBD", "Integrações TOTVS/VAPZA/Sensedia · Python · Oracle/Winthor"),
        ("Jun/2024 — Jul/2025", "Tech Lead", "Kulltech", "C#, .NET Core, SQL Server · APIs REST sob demanda"),
        ("Nov/2022 — Abr/2024", "Tech Lead", "Lis2b / HeadsOn", "C/C++ ISO8583, SLC em C# e MongoDB · Azure DevOps"),
        ("Jan/2014 — Dez/2021", "Sócio-proprietário & Gestor", "Quatervois", "Varejo com 5 lojas em SP · loja virtual em nopCommerce (.NET)"),
        ("2006 — 2013", "Coordenador / Líder Técnico / Dev Sênior", "FNAC (ITLab), SubMarino, B2W, IDS Scheer", "E-commerce de alto volume · .NET, C#, SQL Server, Microsoft CRM"),
    ]
    rh = 64
    H = 24 + rows.__len__() * rh
    body = f'<rect x="{19}" y="24" width="2" height="{H-48}" fill="{BORDER}"/>'
    for i, (when, role, comp, stack) in enumerate(rows):
        y = 24 + i * rh
        body += (f'<circle cx="20" cy="{y+14}" r="6" fill="{BG}" stroke="{TEAL}" stroke-width="2"/>'
                 + f'<text x="44" y="{y+18}" font-family="{SANS}" font-size="17" font-weight="700" fill="{TEXT}">{esc(role)}'
                 + f'<tspan fill="{TEAL}" font-size="15" font-weight="600" dx="10">· {esc(comp)}</tspan></text>'
                 + text(44, y + 40, when, 12, FAINT, 600, True)
                 + text(190, y + 40, stack, 13, MUTED, 500))
    save("experience.svg", svg(W, H, body, "Experiência profissional",
                               "Linha do tempo: Xipptech (2026), Mobicard, EBD, Kulltech, Lis2b/HeadsOn, Quatervois e e-commerce de alto volume de 2006 a 2013."))


# ================================================================== projetos
PROJECTS = [
    ("mobicard", "Mobicard", "em produção", "Cartões de visita digitais, no ar e captando clientes.", "PHP · Laravel · OCI"),
    ("batuara", "Batuara.net", "open source", "CMS exclusivo da Casa de Caridade Caboclo Batuara: site público e painel administrativo.", "Projeto social"),
    ("bela360", "Bela360", "SaaS", "Gestão e automação para salões e barbearias via WhatsApp: agenda, CRM e fidelidade.", "WhatsApp · SaaS"),
    ("pet360", "Pet360", "SaaS", "Negócios pet: prontuário eletrônico, carteira de vacinas e agendamento via WhatsApp.", "WhatsApp · SaaS"),
    ("healthcore", "HealthCore", "SaaS", "Gestão para clínicas e consultórios.", "Saúde · SaaS"),
    ("aluguel", "Alugue.me", "plataforma", "Plataforma de aluguel de itens entre pessoas.", "Marketplace"),
    ("barbear", "Barbear.IA", "IA", "Agendamento inteligente para barbearias.", "IA · Agendamento"),
    ("site", "guelfi.com.br", "site pessoal", "Trajetória completa de 1990 a hoje, currículo e contribuições open source.", "Portfólio · Currículo"),
]


def project_cards() -> None:
    W, H = 432, 150
    for slug, name, tag, desc, stack in PROJECTS:
        body = card(W, H)
        body += f'<rect x="1" y="1" width="4" height="{H-2}" rx="2" fill="url(#g)"/>'
        body += text(26, 38, name, 20, TEAL, 800, True)
        w = chip(0, 0, tag, color=BLUE)[1]
        body += chip(W - 28 - w, 18, tag, color=BLUE)[0]
        for i, l in enumerate(wrap(desc, 52)[:3]):
            body += text(26, 70 + i * 22, l, 14, TEXT, 400)
        body += text(26, 134, stack, 12, FAINT, 600, True)
        save(f"project-{slug}.svg", svg(W, H, body, f"{name}: {desc}"))


# ================================================================== open source
def opensource() -> None:
    W, H = 432, 346
    prs = [
        ("#1572", "Configurações de música do celular + fonte por widget"),
        ("#1709", "Escolher e retomar os players de mídia do celular"),
        ("#1727", "Ouvir áudio do PC (Linux) silenciando as caixas"),
        ("#1794", "Reordenar os players do celular (arrastar e soltar)"),
    ]
    body = card(W, H) + f'<rect x="1" y="1" width="{W-2}" height="4" rx="2" fill="url(#g)"/>'
    body += text(26, 44, "Phonebox", 22, TEAL, 800, True) + text(W - 26, 44, "17k+ ★", 14, WARN, 700, True, "end")
    for i, l in enumerate(wrap("Transforma um Android em painel e terminal de controle estilo Steam Deck para Windows, Linux e macOS. Kotlin e JavaScript.", 52)):
        body += text(26, 72 + i * 20, l, 13, MUTED, 400)
    body += text(26, 144, "4 PRs mesclados na main", 12, FAINT, 700, True)
    for i, (n, t) in enumerate(prs):
        y = 176 + i * 36
        body += (f'<rect x="26" y="{y-16}" width="{W-52}" height="30" rx="8" fill="{PANEL2}" stroke="{BORDER}"/>'
                 + text(38, y + 3, n, 12, TEAL, 800, True)
                 + text(86, y + 3, t, 12, TEXT, 500)
                 + f'<circle cx="{W-42}" cy="{y-1}" r="4" fill="{TEAL}"/>')
    save("project-phonebox.svg", svg(W, H, body, "Phonebox: 4 pull requests mesclados",
                                      "Contribuições ao Phonebox, projeto open source com mais de 17 mil estrelas: PRs 1572, 1709, 1727 e 1794 mesclados."))

    body = card(W, H) + f'<rect x="1" y="1" width="{W-2}" height="4" rx="2" fill="url(#g)"/>'
    body += text(26, 44, "Carcará Code", 22, TEAL, 800, True)
    for i, l in enumerate(wrap("IDE minimalista para Claude Code, em Electron.", 52)):
        body += text(26, 72 + i * 20, l, 13, MUTED, 400)
    body += text(26, 144, "1 PR aceito pelo mantenedor", 12, FAINT, 700, True)
    body += f'<rect x="26" y="162" width="{W-52}" height="96" rx="10" fill="{CODE_BG}" stroke="{BORDER}"/>'
    for i, l in enumerate(wrap("Bug de compatibilidade no Linux/GNOME: app_id ASCII e WM_CLASS em Electron para agrupar o ícone corretamente na dock.", 50)):
        body += text(40, 190 + i * 22, l, 12, TEXT, 500, True)
    save("project-carcara.svg", svg(W, H, body, "Carcará Code: correção de agrupamento do ícone na dock do GNOME"))


# ================================================================== rodapé
def footer() -> None:
    W, H = 880, 84
    body = (f'<rect x="0" y="0" width="{W}" height="2" rx="1" fill="url(#g)"/>'
            + text(W / 2, 46, "Do MS-DOS à era da IA: vamos construir algo juntos?", 17, MUTED, 500, False, "middle")
            + text(W / 2, 70, "disponibilidade imediata para novos projetos e desafios", 12, FAINT, 600, True, "middle"))
    save("footer.svg", svg(W, H, body, "Disponibilidade imediata para novos projetos e desafios"))


if __name__ == "__main__":
    header()
    for slug, num, label in [("about", "01", "Sobre"), ("exp", "02", "Experiência"), ("projects", "03", "Projetos"),
                             ("oss", "04", "Open Source"), ("stack", "05", "Stack"), ("contact", "06", "Contato")]:
        section_title(slug, num, label)
    about()
    experience()
    project_cards()
    opensource()
    footer()
    print("SVGs gerados em", OUT)
