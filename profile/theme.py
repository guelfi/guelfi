"""Tokens do design system do perfil — espelham o tema escuro de guelfi.com.br.

Fonte dos valores: assets/css/style.css do site (tema dark).
"""
from html import escape as _esc

# ---------------------------------------------------------------- cores
BG = "#0a0e14"        # --bg
PANEL = "#0f1520"     # --bg-alt
PANEL2 = "#131a26"    # --bg-raised
BORDER = "#212b3b"    # --border
TEXT = "#e6ebf2"      # --text
MUTED = "#a4afc1"     # --text-muted
FAINT = "#6d7893"     # --text-faint
TEAL = "#3fd3c6"      # --accent
BLUE = "#6c8cff"      # --accent-2
WARN = "#f2b866"      # --warn
CODE_BG = "#0c1119"   # --code-bg

# ---------------------------------------------------------------- tipografia
# Fontes web não carregam dentro de <img>; pilhas com fallback de sistema.
SANS = "Inter, 'Segoe UI', system-ui, -apple-system, Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

# ---------------------------------------------------------------- helpers
def esc(s: str) -> str:
    return _esc(s, quote=True)


def wrap(text: str, width: int) -> list[str]:
    """Quebra texto em linhas de ~width caracteres (sem cortar palavras)."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines


def svg(w: int, h: int, body: str, title: str, desc: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">\n'
        f"<title id=\"t\">{esc(title)}</title><desc id=\"d\">{esc(desc or title)}</desc>\n"
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient></defs>\n'
        f"{body}\n</svg>\n"
    )


def text(x, y, s, size=16, fill=TEXT, weight=400, mono=False, anchor="start", extra=""):
    fam = MONO if mono else SANS
    return (
        f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'
    )


def card(w, h, x=0, y=0, r=14, fill=PANEL, stroke=BORDER):
    return f'<rect x="{x+.5}" y="{y+.5}" width="{w-1}" height="{h-1}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'


def chip(x, y, label, fill=PANEL2, color=TEAL, size=12):
    w = int(len(label) * (size * 0.62) + 20)
    rect = f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="12" fill="{fill}" stroke="{BORDER}"/>'
    return rect + text(x + w / 2, y + 16, label, size, color, 600, True, "middle"), w
