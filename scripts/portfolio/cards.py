"""Page-level layouts: hero, toolkit, section headers, project cards, experience, contact, buttons."""
from __future__ import annotations

from kit import (BLUSH, CORAL, CREAM, FADE, GREEN, INK, LINE, MONO, NAVY, PAPER, PEACH, SANS, SLATE, TYPE, Iso, chips,
                 fmt, mono_width, para, shade, svg_doc, tag, terminal, text, text_width, wrap)

W = 1200
CARD_H = 640

# terminal line colours
OUT = "#C9CCE3"
CMD = "#FFFFFF"
GOOD = "#7CD992"
WARN = PEACH
BAD = "#FF8A70"
DIM = "#8A90B8"

KIND_COLOUR = {"LIVE RUN": GOOD, "FROM THE REPO": PEACH, "REPORTED RESULT": PEACH, "HOW IT WORKS": "#C9CCE3"}


def fit_size(s: str, max_w: float, size: float, ls: float = 0.0, bold=True, min_size=24) -> float:
    while size > min_size and text_width(s, size, ls, bold) > max_w:
        size -= 1
    return size


def label_text(x, y, s, color=CORAL, size=12.5, anchor="start") -> str:
    return text(x, y, s.upper(), size=size, fill=color, weight=700, ls=3.2, family=SANS, anchor=anchor)


# ------------------------------------------------------------------ project card
def backdrop(cx=290, cy=340, r=252) -> str:
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLUSH}" opacity=".75"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 34}" fill="none" stroke="{PEACH}" stroke-width="1.2" '
            f'stroke-dasharray="2 7" opacity=".9"/>')


def project_card(p: dict, scene: str, extra_defs: str = "", shift: float = 22) -> str:
    x0, w = 612, 548
    wrap_w = w - 26
    out = [backdrop(), f'<g transform="translate(0,{shift})">{scene}</g>']
    out.append(text(34, 56, p["number"], size=14, fill=CORAL, weight=700, ls=3, family=SANS))
    out.append(f'<line x1="35" y1="70" x2="35" y2="132" stroke="{NAVY}" stroke-width="1.5"/>')
    out.append(label_text(x0, 58, p["category"]))
    ts = fit_size(p["title"], w, 40, 0.4)
    out.append(text(x0, 106, p["title"], size=ts, fill=INK, weight=700, ls=0.4, family=SANS))
    y = 138
    tl, h = para(x0, y, p["tagline"], wrap_w, size=18, lh=25, fill=CORAL, ls=0.5, weight=600, max_lines=1)
    out.append(tl)
    y += h + 16
    out.append(label_text(x0, y, "What it is", NAVY, 12))
    body, h = para(x0, y + 24, p["what"], wrap_w, size=16, lh=23, fill=SLATE, ls=0.2, max_lines=3)
    out.append(body)
    y += 24 + h + 8
    out.append(label_text(x0, y, "Aim", NAVY, 12))
    body, h = para(x0, y + 24, p["aim"], wrap_w, size=16, lh=23, fill=SLATE, ls=0.2, max_lines=2)
    out.append(body)
    y += 24 + h - 6
    ch, h = chips(x0, y, p["tech"], w, size=12.5)
    if h > 30:
        raise ValueError(f'{p["title"]}: tech chips wrap onto a second row')
    out.append(ch)
    y += h + 16
    term_h = CARD_H - 24 - y
    lines = p["run_lines"]
    need = 28 + 22 + (len(lines) - 1) * 20 + 12
    if term_h < need:
        raise ValueError(f'{p["title"]}: terminal needs {need}px but only {term_h:.0f}px left')
    for s, _ in lines:
        if mono_width(s, 12.5, 0.2) > w - 34:
            raise ValueError(f'{p["title"]}: terminal line too long ({len(s)} chars): {s}')
    out.append(terminal(x0, y, w, term_h, p["run_title"], lines, period=p.get("period", 16), uid=p["slug"][:8],
                        label=p["kind"], label_color=KIND_COLOUR[p["kind"]]))
    return svg_doc(W, CARD_H, "".join(out), title=f'{p["title"]}: {p["tagline"]}', extra_defs=extra_defs)


# ------------------------------------------------------------------ hero
def _icon_code(cx, cy):
    return (f'<circle cx="{cx}" cy="{cy}" r="17" fill="{PAPER}" stroke="{NAVY}" stroke-width="1.5"/>'
            f'<path d="M{cx - 4},{cy - 6} l-6,6 l6,6 M{cx + 4},{cy - 6} l6,6 l-6,6" fill="none" stroke="{NAVY}" '
            f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')


def _icon_mail(cx, cy):
    return (f'<circle cx="{cx}" cy="{cy}" r="17" fill="{PAPER}" stroke="{NAVY}" stroke-width="1.5"/>'
            f'<rect x="{cx - 9}" y="{cy - 6}" width="18" height="12" rx="2" fill="none" stroke="{NAVY}" stroke-width="2"/>'
            f'<path d="M{cx - 9},{cy - 5} l9,6 l9,-6" fill="none" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')


def fake_button(x, y, label, *, dark=True, arrow=True, size=13.5) -> str:
    w = text_width(label, size, 2.2, True) + (66 if arrow else 44)
    h = 48
    fill, fg = (NAVY, PAPER) if dark else (CREAM, NAVY)
    stroke = "" if dark else f' stroke="{NAVY}" stroke-width="1.6"'
    return (f'<rect x="{fmt(x)}" y="{fmt(y + 4)}" width="{fmt(w)}" height="{h}" rx="6" fill="{INK if dark else LINE}"/>'
            f'<g class="bob"><rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{h}" rx="6" fill="{fill}"{stroke}/>'
            + text(x + 22, y + h / 2 + 5, label, size=size, fill=fg, weight=700, ls=2.2, family=SANS)
            + (f'<path d="M{fmt(x + w - 36)},{fmt(y + h / 2)} h15 m-5,-5 l5,5 l-5,5" fill="none" stroke="{CORAL}" '
               f'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>' if arrow else "")
            + "</g>"), w


def hero(scene: str, *, name: str, intro: str, tagline: str, kicker: str) -> str:
    H = 540
    s = [f'<circle cx="905" cy="300" r="282" fill="{BLUSH}" opacity=".6"/>',
         f'<circle cx="905" cy="300" r="244" fill="none" stroke="{PEACH}" stroke-width="1.2" stroke-dasharray="2 7"/>']
    s.append(text(64, 74, "uh", size=36, fill=INK, weight=700, family=TYPE, ls=1))
    s.append(f'<circle cx="114" cy="68" r="5.5" fill="{CORAL}"/>')
    s.append(text(124, H - 52, kicker, size=12.5, fill=NAVY, weight=700, ls=2.6, family=SANS))
    # social rail
    s.append(f'<line x1="64" y1="150" x2="64" y2="270" stroke="{NAVY}" stroke-width="1.5"/>')
    s.append(_icon_code(64, 300) + _icon_mail(64, 344))
    s.append(f'<line x1="64" y1="374" x2="64" y2="470" stroke="{NAVY}" stroke-width="1.5"/>')
    x0 = 124
    s.append(text(x0, 182, "Hello, I'm", size=22, fill=SLATE, weight=500, ls=0.6))
    ns = fit_size(name, 520, 54, 0.4)
    s.append(text(x0, 244, name, size=ns, fill=INK, weight=800, ls=0.4, family=SANS))
    tl, h = para(x0, 292, tagline, 500, size=23, lh=30, fill=CORAL, ls=0.3, weight=700, max_lines=2)
    s.append(tl)
    body, bh = para(x0, 292 + h + 18, intro, 470, size=16.5, lh=27, fill=SLATE, ls=0.6, max_lines=5)
    s.append(body)
    if 292 + h + 18 + bh > H - 40:
        raise ValueError("hero text block is too tall")
    s.append(scene)
    return svg_doc(W, H, "".join(s), title=f"{name}: {tagline}")


def nav_pill(label: str, *, active=False) -> str:
    size = 13
    w = text_width(label, size, 2.4, True) + 40
    body = (f'<rect x="1" y="1" width="{fmt(w)}" height="40" rx="20" fill="{CREAM}" stroke="{NAVY if active else LINE}" stroke-width="1.5"/>'
            + text(1 + w / 2, 26, label, size=size, fill=NAVY, weight=700, ls=2.4, family=SANS, anchor="middle")
            + (f'<rect x="{fmt(1 + w / 2 - 12)}" y="31" width="24" height="3" rx="1.5" fill="{CORAL}"/>' if active else ""))
    return svg_doc(int(w + 2), 42, body, title=label, bg=None)


# ------------------------------------------------------------------ section heading
def section_head(label: str, title: str, sub: str, *, height=220, extra: str = "", sub_w=1000) -> str:
    s = [label_text(80, 82, label), text(80, 136, title, size=fit_size(title, 1040, 44, 0.3), fill=INK, weight=800,
                                          ls=0.3, family=SANS)]
    body, _ = para(80, 174, sub, sub_w, size=17, lh=26, fill=SLATE, ls=0.4, max_lines=2)
    s.append(body)
    s.append(extra)
    return svg_doc(W, height, "".join(s), title=f"{title}. {sub}")


def legend_row(y: int, items: list[tuple[str, str, str]]) -> str:
    out, x = [], 80
    colw = 1040 / len(items)
    for i, (badge, colour, desc) in enumerate(items):
        bx = 80 + i * colw
        bw = text_width(badge, 11.5, 1.8, True) + 26
        out.append(f'<rect x="{fmt(bx)}" y="{y}" width="{fmt(bw)}" height="26" rx="13" fill="{NAVY}"/>')
        out.append(text(bx + bw / 2, y + 17.5, badge, size=11.5, fill=colour, weight=700, ls=1.8, family=SANS,
                         anchor="middle"))
        body, _ = para(bx, y + 52, desc, colw - 36, size=14.5, lh=21, fill=SLATE, ls=0.2, max_lines=3)
        out.append(body)
    return "".join(out)


def divider(numbers: str, title: str, blurb: str, accent: str) -> str:
    H = 104
    iso = Iso(1090, 60, 0.5)
    cube = f'<g class="f">{iso.box(-20, -20, 0, 40, 40, 40, accent)}</g>'
    s = [text(64, 62, numbers, size=15, fill=CORAL, weight=700, ls=2, family=MONO),
         f'<line x1="160" y1="56" x2="196" y2="56" stroke="{NAVY}" stroke-width="1.5"/>',
         text(214, 64, title, size=fit_size(title, 520, 28, 0.3), fill=INK, weight=800, ls=0.3, family=SANS)]
    body, _ = para(760, 50, blurb, 250, size=14, lh=20, fill=SLATE, ls=0.2, max_lines=2)
    s.append(body)
    s.append(cube)
    return svg_doc(W, H, "".join(s), title=f"{numbers} {title}. {blurb}", radius=18)


# ------------------------------------------------------------------ toolkit
def keycap(x, y, label, accent, delay) -> tuple[str, float]:
    size = 14
    w = text_width(label, size, 0.6, True) + 34
    h = 40
    s = (f'<g><rect x="{fmt(x)}" y="{fmt(y + 6)}" width="{fmt(w)}" height="{h}" rx="9" fill="{shade(accent, .62)}"/>'
         f'<g class="press" style="animation-delay:{delay:.2f}s">'
         f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{h}" rx="9" fill="{PAPER}" stroke="{accent}" stroke-width="1.6"/>'
         f'<rect x="{fmt(x + 10)}" y="{fmt(y + h - 7)}" width="{fmt(w - 20)}" height="3" rx="1.5" fill="{accent}" opacity=".55"/>'
         + text(x + w / 2, y + 25.5, label, size=size, fill=INK, weight=650, ls=0.6, anchor="middle") + "</g></g>")
    return s, w


def toolkit(groups: list[tuple[str, str, list[str]]]) -> str:
    top = 218
    row_h = 66
    H = top + row_h * len(groups) + 34
    s = [label_text(80, 82, "Skills"),
         text(80, 136, "What I build with", size=44, fill=INK, weight=800, ls=0.3, family=SANS)]
    body, _ = para(80, 174, "Every tool here is used in at least one of the projects below.", 1000, size=17, lh=26,
                   fill=SLATE, ls=0.4)
    s.append(body)
    k = 0
    for gi, (name, accent, items) in enumerate(groups):
        y = top + gi * row_h
        s.append(f'<rect x="80" y="{y + 12}" width="8" height="18" rx="2" fill="{accent}"/>')
        s.append(text(100, y + 27, name.upper(), size=12.5, fill=NAVY, weight=700, ls=2.4, family=SANS))
        x = 330
        for it in items:
            cap, w = keycap(x, y, it, accent, -4.8 + (k * 0.18) % 4.8)
            if x + w > 1130:
                raise ValueError(f"toolkit row '{name}' is too wide")
            s.append(cap)
            x += w + 12
            k += 1
    return svg_doc(W, H, "".join(s), title="Skills: " + "; ".join(f"{n}: {', '.join(i)}" for n, _, i in groups))


# ------------------------------------------------------------------ experience
def experience(entries: list[dict], certs: list[str]) -> str:
    top = 230
    s = [label_text(80, 82, "Experience"),
         text(80, 136, "Skills, applied at work", size=44, fill=INK, weight=800, ls=0.3, family=SANS)]
    body, _ = para(80, 174, "Newest first: what I did, the tools I used, and the side projects I built in each period.", 1000,
                   size=17, lh=26, fill=SLATE, ls=0.4)
    s.append(body)
    line_x, cx = 262, 300
    y = top
    blocks = []
    for i, e in enumerate(entries):
        y0 = y
        b = []
        b.append(text(line_x - 30, y0 + 22, e["dates"], size=13, fill=NAVY, weight=700, ls=1.2, family=SANS, anchor="end"))
        if e.get("now"):
            b.append(f'<circle cx="{line_x}" cy="{y0 + 16}" r="13" fill="{CORAL}" opacity=".25" class="pulse"/>')
        b.append(f'<circle cx="{line_x}" cy="{y0 + 16}" r="7" fill="{CORAL if e.get("now") else NAVY}" stroke="{CREAM}" stroke-width="3"/>')
        b.append(text(cx, y0 + 24, e["role"], size=fit_size(e["role"], 820, 23, 0.2), fill=INK, weight=800, ls=0.2, family=SANS))
        b.append(text(cx, y0 + 50, e["org"], size=15, fill=CORAL, weight=700, ls=0.8))
        d, dh = para(cx, y0 + 78, e["desc"], 820, size=15.5, lh=23, fill=SLATE, ls=0.2, max_lines=2)
        b.append(d)
        yy = y0 + 78 + dh - 8
        b.append(text(cx, yy + 17, "APPLIED", size=11, fill=NAVY, weight=700, ls=2.2, family=SANS))
        ch, chh = chips(cx + 84, yy, e["skills"], 760, size=12.5)
        b.append(ch)
        yy += chh + 10
        if e.get("tools"):
            b.append(text(cx, yy + 17, "TOOLS", size=11, fill=NAVY, weight=700, ls=2.2, family=SANS))
            ch, chh = chips(cx + 84, yy, e["tools"], 760, size=12.5, fill=NAVY, stroke=NAVY, color=PAPER)
            b.append(ch)
            yy += chh + 10
        if e.get("projects"):
            b.append(text(cx, yy + 17, "BUILT", size=11, fill=CORAL, weight=700, ls=2.2, family=SANS))
            ch, chh = chips(cx + 84, yy, e["projects"], 760, size=12.5, stroke=CORAL, color=CORAL, fill=BLUSH)
            b.append(ch)
            yy += chh + 10
        y = yy + 34
        blocks.append("".join(b))
    s.append(f'<line x1="{line_x}" y1="{top + 16}" x2="{line_x}" y2="{y - 40}" stroke="{NAVY}" stroke-width="1.5" '
             f'stroke-dasharray="3 6" opacity=".6"/>')
    s.extend(blocks)
    s.append(f'<rect x="80" y="{y}" width="1040" height="1" fill="{LINE}"/>')
    s.append(text(80, y + 40, "CERTIFICATES", size=12, fill=NAVY, weight=700, ls=2.4, family=SANS))
    ch, chh = chips(250, y + 20, certs, 880, size=12.5)
    s.append(ch)
    H = y + 20 + chh + 44
    return svg_doc(W, H, "".join(s), title="Experience: " + "; ".join(f'{e["role"]}, {e["org"]} ({e["dates"]})' for e in entries))


# ------------------------------------------------------------------ contact
def contact(email: str, github: str) -> str:
    H = 340
    s = [label_text(80, 82, "Contact"),
         text(80, 136, "Let's build something useful", size=44, fill=INK, weight=800, ls=0.3, family=SANS)]
    body, bh = para(80, 176, "Questions about a project, an idea to explore together, or feedback on the code: "
                             "email is the quickest way to reach me.", 620, size=17, lh=27, fill=SLATE, ls=0.4, max_lines=3)
    s.append(body)
    y = 176 + bh + 18
    s.append(_icon_mail(97, y + 2) + text(126, y + 8, email, size=17, fill=INK, weight=700, family=MONO, ls=0.4))
    s.append(_icon_code(97, y + 46) + text(126, y + 52, github, size=17, fill=INK, weight=700, family=MONO, ls=0.4))
    iso = Iso(960, 150, 1.0)
    env = (iso.box(-60, -40, 0, 120, 80, 8, PAPER, left="#E2DBCF", right="#D2C9BA")
           + iso.path([(-60, -40, 8), (0, 0, 8), (60, -40, 8)], CORAL, 2.6)
           + iso.disc(0, 0, 9, 12, CORAL))
    s.append(f'<ellipse cx="960" cy="290" rx="120" ry="18" fill="{INK}" opacity=".07"/>')
    s.append(f'<g class="f">{env}</g>')
    for i, (dx, dy) in enumerate(((-150, 10), (140, -30), (120, 80))):
        s.append(f'<g class="{["f2", "f3", "f"][i]}"><circle cx="{960 + dx}" cy="{150 + dy}" r="{6 - i}" fill="{[CORAL, PEACH, NAVY][i]}"/></g>')
    s.append(iso.path([(-140, 60, 0), (-60, 20, 4)], NAVY, 1.6, cls="flowslow", opacity=".6"))
    return svg_doc(W, H, "".join(s), title=f"Contact: {email} · {github}")


# ------------------------------------------------------------------ buttons
def button(label: str, *, dark=True, arrow=True) -> str:
    b, w = fake_button(2, 2, label, dark=dark, arrow=arrow)
    return svg_doc(int(w + 4), 58, b, title=label, bg=None)
