"""Isometric illustrations: one animated scene per project, plus the hero desk.

Each scene function returns (svg_fragment, extra_defs). Scenes are drawn for the left
560 x 600 area of a project card (centre around x=290, y=330).
"""
from __future__ import annotations

import math

from kit import (BLUSH, CORAL, CORAL_D, CREAM, GREEN, INK, Iso, LINE, MONO, NAVY, PAPER, PEACH, SKY, SLATE, WATER,
                 faces, fmt, mix, shade, side_grad, sphere_grad, tag, text)

PLAT_TOP, PLAT_LEFT, PLAT_RIGHT = PAPER, "#ECE6DC", "#DCD3C5"


# ------------------------------------------------------------------ building blocks
def platform(iso: Iso, w=230, d=230, h=16, grid=True, top=PLAT_TOP) -> str:
    s = [iso.box(0, 0, -h, w, d, h, top, top=top, left=PLAT_LEFT, right=PLAT_RIGHT)]
    if grid:
        for i in range(1, int(w // 23)):
            s.append(iso.line((i * 23, 0, 0), (i * 23, d, 0), LINE, 1))
        for j in range(1, int(d // 23)):
            s.append(iso.line((0, j * 23, 0), (w, j * 23, 0), LINE, 1))
    return "".join(s)


def pawn(iso: Iso, x, y, color, z=0, s=1.0, grad=None, cls="") -> str:
    g = grad or {CORAL: "cy-coral", NAVY: "cy-navy", PEACH: "cy-peach", GREEN: "cy-green"}.get(color, "cy-paper")
    sg = {CORAL: "sp-coral", NAVY: "sp-navy", PEACH: "sp-peach", GREEN: "sp-green"}.get(color, "sp-paper")
    c = f' class="{cls}"' if cls else ""
    return (f"<g{c}>" + iso.disc(x, y, z, 11 * s, INK, opacity=".10")
            + iso.cyl(x, y, z, 9 * s, 24 * s, color, grad=g)
            + iso.sphere(x, y, z + 24 * s + 10 * s, 8.5 * s, sg) + "</g>")


def server(iso: Iso, x, y, z, w, d, h, color=NAVY, rows=5, led=CORAL) -> str:
    s = [iso.box(x, y, z, w, d, h, color)]
    s.append(f'<g transform="{iso.m_right(x + w, y + d, z + h)}">')
    step = (h - 12) / rows
    for r in range(rows):
        v = 8 + r * step
        s.append(f'<rect x="6" y="{fmt(v)}" width="{fmt(d - 12)}" height="{fmt(step - 5)}" rx="2" fill="{shade(color, 0.6)}"/>')
        s.append(f'<circle cx="{fmt(d - 12)}" cy="{fmt(v + (step - 5) / 2)}" r="2.2" fill="{led}" class="blink" '
                 f'style="animation-delay:-{r * 0.37:.2f}s"/>')
    s.append("</g>")
    return "".join(s)


def monitor(iso: Iso, x, y, z, w, h, content: str, color=NAVY, screen=INK, stand=True) -> str:
    s = []
    if stand:
        s.append(iso.box(x + w / 2 - 8, y - 4, z, 16, 10, 22, shade(color, 0.85)))
        s.append(iso.box(x + w / 2 - 22, y - 12, z, 44, 24, 3, color))
        z += 22
    s.append(iso.box(x, y, z, w, 6, h, color))
    s.append(f'<g transform="{iso.m_left(x, y + 6, z + h)}"><rect x="4" y="4" width="{fmt(w - 8)}" height="{fmt(h - 8)}" '
             f'rx="2" fill="{screen}"/>{content}</g>')
    return "".join(s)


def paper(iso: Iso, x, y, z, w, d, lines=4, color=PAPER, ink=SLATE, cls="") -> str:
    s = [iso.box(x, y, z, w, d, 3, color, left="#E2DBCF", right="#D2C9BA")]
    s.append(f'<g transform="{iso.m_top(x, y, z + 3)}">')
    for i in range(lines):
        lw = (w - 14) * (0.55 if i == 0 else (0.9 if i % 2 else 0.75))
        s.append(f'<rect x="7" y="{fmt(7 + i * (d - 12) / lines)}" width="{fmt(lw)}" height="2.6" rx="1.3" '
                 f'fill="{CORAL if i == 0 else ink}" opacity="{1 if i == 0 else .55}"/>')
    s.append("</g>")
    c = f' class="{cls}"' if cls else ""
    return f"<g{c}>" + "".join(s) + "</g>"


def halo(iso: Iso, x, y, r, color, opacity=".3", cls="pulse") -> str:
    """A soft pulsing ring on the floor (opacity lives on the wrapper so the animation can scale it)."""
    return f'<g opacity="{opacity}">{iso.disc(x, y, 1, r, color, cls=cls)}</g>'


def float_group(inner: str, cls="f") -> str:
    return f'<g class="{cls}">{inner}</g>'


def at(iso: Iso, x, y, z, dy=0) -> tuple[float, float]:
    px, py = iso.p(x, y, z)
    return px, py + dy


def label(iso: Iso, x, y, z, s, dy=-22, dark=True, dx=0) -> str:
    px, py = iso.p(x, y, z)
    return tag(px + dx, py + dy, s, dark=dark)


def leader(iso: Iso, a, b, color=NAVY) -> str:
    return iso.line(a, b, color, 1.2, dash="2 4", opacity=".7")


# ------------------------------------------------------------------ 01 A-Guard
def scene_aguard():
    iso = Iso(290, 240)
    s = [platform(iso)]
    nodes = [(182, 30, 78, "sp-coral", 9), (214, 70, 46, "sp-navy", 8), (160, 62, 112, "sp-peach", 8), (214, 18, 122, "sp-navy", 7)]
    hub = (125, 125, 98)
    for (x, y, z, *_r) in nodes:
        s.append(iso.line((x, y, z), hub, SLATE, 1.6, cls="flowslow"))
    s.append(iso.line(nodes[0][:3], nodes[1][:3], SLATE, 1.4, opacity=".6"))
    s.append(iso.line(nodes[0][:3], nodes[2][:3], SLATE, 1.4, opacity=".6"))
    s.append(iso.line(nodes[0][:3], nodes[3][:3], SLATE, 1.4, opacity=".6"))
    s.append(float_group("".join(iso.sphere(x, y, z, r, g) for x, y, z, g, r in nodes), "f2"))
    # payment / login / device events
    cards = ""
    for i, col in enumerate((PEACH, PAPER, CORAL)):
        cards += iso.box(18, 160, 2 + i * 7, 46, 32, 4, col, left=shade(col, .9) if col == PAPER else None)
    s.append(float_group(cards, "f3"))
    s.append(iso.path([(62, 176, 26), (80, 168, 40), (95, 150, 46)], CORAL, 2.4, cls="flow"))
    # the risk engine
    s.append(server(iso, 95, 95, 0, 60, 60, 86))
    s.append(f'<g transform="{iso.m_left(95, 155, 86)}"><rect x="10" y="12" width="40" height="8" rx="2" fill="{CORAL}" class="glow"/>'
             f'<rect x="10" y="26" width="28" height="4" rx="2" fill="{PEACH}" opacity=".8"/>'
             f'<rect x="10" y="36" width="34" height="4" rx="2" fill="{PEACH}" opacity=".5"/></g>')
    s.append(f'<g class="pulse">{iso.sphere(125, 125, 100, 9, "sp-coral")}</g>')
    # decisions
    s.append(iso.path([(155, 128, 34), (172, 150, 24), (184, 162, 12)], NAVY, 2.2, cls="flow"))
    for i, (col, cls) in enumerate(((GREEN, "pulse"), (PEACH, "pulse2"), (CORAL, "pulse3"))):
        s.append(f'<g class="{cls}">' + iso.box(186, 150 + i * 30, 0, 22, 22, 22, col) + "</g>")
    s.append(label(iso, 40, 176, 34, "payments · logins · devices", dy=-46, dx=-18))
    s.append(label(iso, 125, 125, 120, "risk engine", dy=-34, dark=False))
    s.append(label(iso, 200, 40, 128, "entity graph", dy=-26, dark=False, dx=26))
    s.append(label(iso, 220, 200, 22, "approve · review · block", dy=34, dx=56))
    return "".join(s), ""


# ------------------------------------------------------------------ 02 SentinelForge
def scene_sentinel():
    iso = Iso(290, 236)
    s = [platform(iso)]
    tl = "".join(f'<rect x="{12 + (i % 4) * 4}" y="{14 + i * 9}" width="{w}" height="5" rx="2.5" fill="{c}"/>'
                 for i, (w, c) in enumerate(((52, CORAL), (40, PEACH), (64, "#8F95BF"), (30, CORAL), (48, PEACH),
                                             (58, "#8F95BF"))))
    grid = "".join(f'<rect x="{88 + (i % 3) * 10}" y="{16 + (i // 3) * 10}" width="7" height="7" rx="1.5" '
                   f'fill="{CORAL if i in (0, 4, 7) else "#3A4070"}"/>' for i in range(12))
    s.append(monitor(iso, 40, 28, 0, 124, 76, tl + grid + f'<rect x="88" y="60" width="28" height="4" rx="2" fill="{PEACH}" class="glow"/>'))
    # vendor building
    s.append(iso.box(168, 108, 0, 40, 40, 64, PEACH))
    win = "".join(f'<rect x="{6 + c * 11}" y="{8 + r * 12}" width="7" height="7" rx="1" fill="{shade(PEACH, .6)}"/>'
                  for r in range(4) for c in range(3))
    s.append(f'<g transform="{iso.m_right(208, 148, 64)}">{win}</g>')
    # identity pawns
    for i, (col, ok) in enumerate(((NAVY, True), (NAVY, False), (PEACH, True), (CORAL, False))):
        x, y = 54 + i * 30, 186 - i * 8
        s.append(pawn(iso, x, y, col, s=0.9))
        mark = GREEN if ok else CORAL
        px, py = iso.p(x, y, 62)
        s.append(f'<g class="{"pulse" if ok else "pulse2"}"><circle cx="{fmt(px)}" cy="{fmt(py)}" r="7" fill="{mark}"/>'
                 + (f'<path d="M{fmt(px - 3)},{fmt(py)} l2.2,2.4 l4,-4.6" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
                    if ok else f'<path d="M{fmt(px - 2.6)},{fmt(py - 2.6)} l5.2,5.2 m0,-5.2 l-5.2,5.2" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>')
                 + "</g>")
    # reports
    rep = "".join(paper(iso, 186, 182, i * 4, 36, 28, 3) for i in range(3))
    s.append(float_group(rep, "f3"))
    s.append(iso.path([(164, 70, 40), (196, 120, 60)], NAVY, 2, cls="flowslow", opacity=".7"))
    s.append(iso.path([(150, 160, 10), (184, 190, 14)], CORAL, 2.2, cls="flow"))
    # shield
    sx, sy = iso.p(24, 120, 70)
    s.append(f'<g class="f2"><path transform="translate({fmt(sx + 5)},{fmt(sy + 5)})" d="M0,-30 L24,-20 L24,4 C24,20 12,30 0,36 C-12,30 -24,20 -24,4 L-24,-20 Z" fill="{shade(NAVY, .7)}"/>'
             f'<path transform="translate({fmt(sx)},{fmt(sy)})" d="M0,-30 L24,-20 L24,4 C24,20 12,30 0,36 C-12,30 -24,20 -24,4 L-24,-20 Z" fill="{NAVY}"/>'
             f'<path transform="translate({fmt(sx)},{fmt(sy)})" d="M-9,2 l6,7 l13,-15" stroke="{PEACH}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    s.append(label(iso, 100, 40, 128, "timeline · IOCs · ATT&CK", dy=-26))
    s.append(label(iso, 188, 128, 70, "vendor risk", dy=-22, dark=False, dx=24))
    s.append(label(iso, 90, 190, 0, "joiner · mover · leaver audit", dy=40, dx=-30))
    s.append(label(iso, 204, 196, 14, "report", dy=30, dark=False, dx=34))
    return "".join(s), ""


# ------------------------------------------------------------------ 03 Eagle Eye
def scene_eagle():
    iso = Iso(290, 236)
    s = [platform(iso)]
    s.append(server(iso, 18, 28, 0, 36, 36, 96, rows=6))
    s.append(server(iso, 18, 74, 0, 36, 36, 74, rows=5, led=PEACH))
    # radar screen
    radar = (f'<circle cx="64" cy="44" r="30" fill="none" stroke="#3A4070" stroke-width="1.5"/>'
             f'<circle cx="64" cy="44" r="18" fill="none" stroke="#3A4070" stroke-width="1.5"/>'
             f'<g class="spin"><circle cx="64" cy="44" r="30" fill="#000" fill-opacity="0"/><path d="M64,44 L94,44 A30,30 0 0 0 85,23 Z" fill="{CORAL}" opacity=".55"/></g>'
             f'<path d="M40,44 Q64,22 88,44 Q64,66 40,44 Z" fill="none" stroke="{PEACH}" stroke-width="2.4"/>'
             f'<circle cx="64" cy="44" r="7" fill="{PEACH}"/><circle cx="64" cy="44" r="3" fill="{INK}"/>'
             f'<circle cx="80" cy="30" r="2.6" fill="{CORAL}" class="blink"/>')
    s.append(monitor(iso, 86, 70, 0, 128, 88, radar))
    # log packets flowing
    for i in range(3):
        s.append(f'<g class="{["f", "f2", "f3"][i]}">' + iso.box(62 + i * 7, 64 + i * 14, 40 + i * 12, 10, 10, 10, [CORAL, PEACH, PAPER][i]) + "</g>")
    s.append(iso.path([(54, 60, 60), (86, 96, 70)], CORAL, 2.2, cls="flow"))
    # envelope (phishing)
    env = iso.box(150, 176, 18, 46, 30, 6, PAPER, left="#E2DBCF", right="#D2C9BA")
    env += iso.path([(150, 176, 24), (173, 191, 24), (196, 176, 24)], CORAL, 2)
    s.append(float_group(env, "f2"))
    # cloud (Azure)
    cloud = "".join(iso.sphere(x, y, z, r, "sp-sky") for x, y, z, r in ((196, 112, 110, 11), (208, 100, 116, 13), (220, 92, 108, 10)))
    s.append(float_group(cloud, "f3"))
    px, py = iso.p(173, 191, 40)
    s.append(f'<circle cx="{fmt(px)}" cy="{fmt(py)}" r="10" fill="none" stroke="{CORAL}" stroke-width="2" class="pulse"/>')
    s.append(label(iso, 36, 50, 110, "Windows · AD · Sysmon", dy=-22))
    s.append(label(iso, 214, 76, 0, "detect · score · case", dy=34, dark=False, dx=40))
    s.append(label(iso, 214, 96, 128, "Azure", dy=-18, dx=12))
    s.append(label(iso, 173, 191, 26, "phishing", dy=36, dark=False, dx=34))
    return "".join(s), ""


# ------------------------------------------------------------------ 04 Credit risk
def scene_credit():
    iso = Iso(290, 236)
    s = [platform(iso)]
    gold = "#E9B44C"
    # borrower data: coin stacks at the back left
    for (x, y, n) in ((30, 92, 5), (56, 70, 8), (30, 50, 3)):
        s.append("".join(iso.cyl(x, y, i * 6, 13, 6, gold, top=shade(gold, 1.3)) for i in range(n)))
    # application form at the front left
    s.append(float_group(paper(iso, 40, 160, 8, 58, 42, 5), "f2"))
    s.append(iso.path([(72, 84, 30), (96, 104, 36)], CORAL, 2.2, cls="flow"))
    s.append(iso.path([(84, 172, 16), (104, 150, 26)], CORAL, 2.2, cls="flow"))
    # the model
    s.append(iso.box(96, 96, 0, 56, 56, 58, NAVY))
    s.append(f'<g transform="{iso.m_left(96, 152, 58)}">' + "".join(
        f'<rect x="{9 + i * 10}" y="{46 - h}" width="7" height="{h}" rx="1" fill="{c}"/>'
        for i, (h, c) in enumerate(((10, PEACH), (18, PEACH), (26, CORAL), (34, CORAL)))) + "</g>")
    s.append(f'<g class="pulse">{iso.sphere(124, 124, 74, 8, "sp-coral")}</g>')
    # the output gauge on the right
    gauge = (f'<path d="M14,62 A40,40 0 0 1 94,62" fill="none" stroke="{GREEN}" stroke-width="9"/>'
             f'<path d="M66,25 A40,40 0 0 1 94,62" fill="none" stroke="{PEACH}" stroke-width="9"/>'
             f'<path d="M84,38 A40,40 0 0 1 94,62" fill="none" stroke="{CORAL}" stroke-width="9"/>'
             f'<g><line x1="54" y1="62" x2="26" y2="44" stroke="{PAPER}" stroke-width="3" stroke-linecap="round"/>'
             f'<animateTransform attributeName="transform" type="rotate" values="0 54 62;10 54 62;-4 54 62;0 54 62" dur="5s" repeatCount="indefinite"/></g>'
             f'<circle cx="54" cy="62" r="5" fill="{PAPER}"/>'
             f'<text x="54" y="80" font-size="9" fill="{PEACH}" text-anchor="middle" letter-spacing="1" font-weight="700">LOW RISK</text>')
    s.append(monitor(iso, 156, 22, 0, 108, 90, gauge))
    s.append(iso.path([(152, 110, 30), (186, 30, 40)], NAVY, 2, cls="flow"))
    s.append(label(iso, 40, 70, 54, "borrower data", dy=-26, dark=False, dx=-20))
    s.append(label(iso, 124, 124, 90, "XGBoost + SHAP", dy=-30))
    s.append(label(iso, 70, 182, 10, "application", dy=40, dark=False, dx=-24))
    s.append(label(iso, 210, 28, 134, "default probability", dy=-30, dx=10))
    return "".join(s), ""

# ------------------------------------------------------------------ 05 PeoplePulse
def scene_people():
    iso = Iso(290, 238)
    s = [platform(iso)]
    bars = "".join(f'<rect x="{12 + i * 15}" y="{70 - h}" width="10" height="{h}" rx="2" fill="{c}"/>'
                   for i, (h, c) in enumerate(((22, "#8F95BF"), (48, CORAL), (40, PEACH), (30, "#8F95BF"), (56, CORAL), (18, PEACH))))
    s.append(monitor(iso, 120, 22, 0, 108, 84, bars + f'<rect x="12" y="10" width="40" height="4" rx="2" fill="{PEACH}"/>'))
    pos = [(30 + c * 34, 96 + r * 36) for r in range(3) for c in range(4)]
    risky = {5, 10}
    for i, (x, y) in enumerate(pos):
        col = CORAL if i in risky else (NAVY if i % 3 else PEACH)
        if i in risky:
            s.append(halo(iso, x, y, 18, CORAL))
        s.append(pawn(iso, x, y, col, s=0.82))
    s.append(label(iso, 75, 140, 60, "1,470 employees", dy=-60, dark=False, dx=-40))
    s.append(label(iso, 174, 64, 120, "attrition drivers", dy=-20))
    px, py = iso.p(98, 168, 50)
    s.append(tag(px + 60, py + 104, "flagged for a supportive check-in"))
    return "".join(s), ""


# ------------------------------------------------------------------ 06 Human skeleton
def scene_skeleton():
    iso = Iso(300, 236)
    s = [platform(iso)]
    s.append(iso.tile(26, 120, 0.5, 70, 70, CORAL, opacity=".18"))
    hx, hy = iso.p(60, 154, 0)
    j = lambda dx, dy: (hx + dx, hy + dy)   # noqa: E731
    pelvis, chest, head = j(0, -62), j(0, -104), j(0, -124)
    sh_l, sh_r = j(-14, -100), j(14, -100)
    knee_l, knee_r, foot_l, foot_r = j(-9, -34), j(9, -34), j(-11, -2), j(11, -2)
    hip_l, hip_r = j(-8, -62), j(8, -62)
    bone = lambda a, b, w=4: (f'<line x1="{fmt(a[0])}" y1="{fmt(a[1])}" x2="{fmt(b[0])}" y2="{fmt(b[1])}" '   # noqa: E731
                             f'stroke="{NAVY}" stroke-width="{w}" stroke-linecap="round"/>')
    jt = lambda p, r=4.2, c=CORAL: f'<circle cx="{fmt(p[0])}" cy="{fmt(p[1])}" r="{r}" fill="{c}"/>'   # noqa: E731
    body = [bone(pelvis, chest, 5), bone(chest, head, 4), bone(sh_l, sh_r, 4), bone(hip_l, hip_r, 4),
            bone(hip_l, knee_l), bone(knee_l, foot_l), bone(hip_r, knee_r), bone(knee_r, foot_r)]
    arm = lambda sh, d: (bone(sh, (sh[0] + d * 6, sh[1] + 26)) + bone((sh[0] + d * 6, sh[1] + 26), (sh[0] + d * 10, sh[1] + 50))   # noqa: E731
                         + jt((sh[0] + d * 6, sh[1] + 26), 3.6) + jt((sh[0] + d * 10, sh[1] + 50), 3.4, PEACH))
    arms = (f'<g>{arm(sh_l, -1)}<animateTransform attributeName="transform" type="rotate" '
            f'values="0 {fmt(sh_l[0])} {fmt(sh_l[1])};150 {fmt(sh_l[0])} {fmt(sh_l[1])};150 {fmt(sh_l[0])} {fmt(sh_l[1])};0 {fmt(sh_l[0])} {fmt(sh_l[1])};0 {fmt(sh_l[0])} {fmt(sh_l[1])}" '
            f'keyTimes="0;.35;.5;.85;1" dur="4s" repeatCount="indefinite"/></g>'
            f'<g>{arm(sh_r, 1)}<animateTransform attributeName="transform" type="rotate" '
            f'values="0 {fmt(sh_r[0])} {fmt(sh_r[1])};-150 {fmt(sh_r[0])} {fmt(sh_r[1])};-150 {fmt(sh_r[0])} {fmt(sh_r[1])};0 {fmt(sh_r[0])} {fmt(sh_r[1])};0 {fmt(sh_r[0])} {fmt(sh_r[1])}" '
            f'keyTimes="0;.35;.5;.85;1" dur="4s" repeatCount="indefinite"/></g>')
    joints = "".join(jt(p) for p in (pelvis, chest, sh_l, sh_r, knee_l, knee_r, hip_l, hip_r)) + jt(foot_l, 3.6, PEACH) + jt(foot_r, 3.6, PEACH)
    s.append(f'<g>{"".join(body)}{arms}{joints}<circle cx="{fmt(head[0])}" cy="{fmt(head[1])}" r="11" fill="{NAVY}"/>'
             f'<circle cx="{fmt(head[0] + 3)}" cy="{fmt(head[1] - 3)}" r="3" fill="{PEACH}" opacity=".7"/></g>')
    # sequence frames and LSTM cells
    for i in range(4):
        x = 118 + i * 26
        s.append(iso.box(x, 58, 0, 18, 18, 30 + i * 4, NAVY if i < 3 else CORAL))
        px, py = iso.p(x + 9, 67, 40 + i * 4)
        s.append(f'<circle cx="{fmt(px)}" cy="{fmt(py - 6)}" r="3" fill="{PEACH}" class="{["pulse", "pulse2", "pulse3", "pulse"][i]}"/>')
        if i < 3:
            s.append(iso.path([(x + 18, 67, 20), (x + 26, 67, 20)], CORAL, 2.2, cls="flow"))
    for i in range(3):
        s.append(f'<g class="{["f", "f2", "f3"][i]}">' + iso.box(124 + i * 22, 120 + i * 6, 6 + i * 4, 20, 20, 3,
                                                                   PAPER, left="#E2DBCF", right="#D2C9BA") + "</g>")
    s.append(iso.path([(96, 160, 40), (120, 126, 20)], CORAL, 2.2, cls="flow"))
    s.append(iso.path([(150, 112, 20), (140, 80, 30)], NAVY, 2, cls="flowslow"))
    s.append(iso.box(196, 150, 0, 34, 34, 22, GREEN))
    s.append(iso.path([(214, 76, 40), (210, 150, 22)], GREEN, 2.2, cls="flow"))
    s.append(label(iso, 60, 154, 120, "3D joint positions", dy=-42, dark=False, dx=-6))
    s.append(label(iso, 160, 58, 90, "LSTM over time", dy=-30))
    s.append(label(iso, 213, 167, 22, "exercise quality", dy=-36, dx=40, dark=False))
    return "".join(s), ""


# ------------------------------------------------------------------ 07 Object recognition
def scene_objrec():
    iso = Iso(300, 232)
    s = [platform(iso, 240, 230)]
    icons = [
        f'<circle cx="18" cy="22" r="10" fill="{CORAL}"/><path d="M18,12 q3,-6 8,-6" stroke="{GREEN}" stroke-width="2.4" fill="none"/>',
        f'<rect x="6" y="18" width="26" height="9" rx="3" fill="{SKY}"/><rect x="11" y="12" width="15" height="8" rx="3" fill="{SKY}"/>'
        f'<circle cx="12" cy="28" r="3.4" fill="{INK}"/><circle cx="26" cy="28" r="3.4" fill="{INK}"/>',
        f'<circle cx="18" cy="20" r="5" fill="{PEACH}"/>' + "".join(
            f'<circle cx="{18 + 7 * math.cos(a):.1f}" cy="{20 + 7 * math.sin(a):.1f}" r="4" fill="{CORAL}" opacity=".85"/>'
            for a in [i * math.pi / 3 for i in range(6)]) + f'<line x1="18" y1="26" x2="18" y2="36" stroke="{GREEN}" stroke-width="2"/>',
    ]
    # conv / pooling layers shrinking towards the output
    layers = [(96, 28, 150, 104, NAVY), (118, 44, 118, 86, SLATE), (138, 58, 90, 68, NAVY), (156, 70, 66, 52, SLATE)]
    for (x, y, d, h, col) in layers:
        s.append(iso.box(x, y, 0, 8, d, h, col))
    for i in range(5):
        s.append(iso.sphere(186, 78 + i * 12, 16 + i * 8, 5, "sp-peach" if i % 2 else "sp-coral",
                            cls=["pulse", "pulse2", "pulse3", "pulse", "pulse2"][i]))
    s.append(iso.box(206, 150, 0, 26, 26, 36, CORAL))
    s.append(iso.path([(166, 104, 36), (182, 104, 36)], CORAL, 2.2, cls="flow"))
    s.append(iso.path([(192, 130, 30), (212, 152, 30)], CORAL, 2.2, cls="flow"))
    # input images, in front of the stack so they stay visible
    for i, ic in enumerate(icons):
        x, y, z = 14 + i * 16, 132 + i * 34, 18
        f = iso.box(x, y, z, 36, 4, 36, PAPER, left="#FFFFFF", right="#D9D1C3")
        f += f'<g transform="{iso.m_left(x, y + 4, z + 36)}">{ic}</g>'
        s.append(float_group(f, ["f", "f2", "f3"][i]))
    s.append(iso.path([(56, 150, 40), (96, 120, 50)], CORAL, 2.2, cls="flow"))
    s.append(label(iso, 40, 200, 18, "32×32 images", dy=46, dark=False, dx=-44))
    s.append(label(iso, 104, 40, 110, "conv + pooling", dy=-30))
    s.append(label(iso, 186, 90, 60, "dense 128", dy=-34, dark=False, dx=30))
    s.append(label(iso, 219, 163, 0, "1 of 100 classes", dy=42, dx=40))
    return "".join(s), ""

# ------------------------------------------------------------------ 08 Recommendation engine
def scene_recommend():
    iso = Iso(290, 236)
    s = [platform(iso)]
    ux, uy = 48, 176
    grid = [(132 + c * 32, 36 + r * 36) for r in range(3) for c in range(3)]
    match = {1, 4, 8}
    for i, (x, y) in enumerate(grid):
        if i in match:
            s.append(iso.path([(ux, uy, 30), (x, y, 30)], GREEN, 2.2, cls="flow"))
    for i, (x, y) in enumerate(grid):
        if i in match:
            s.append(halo(iso, x, y, 16, GREEN))
            s.append(pawn(iso, x, y, GREEN, s=0.8))
        else:
            s.append(f'<g opacity=".55">{pawn(iso, x, y, NAVY if i % 2 else PEACH, s=0.8)}</g>')
    s.append(pawn(iso, ux, uy, CORAL, s=1.15))
    px, py = iso.p(ux, uy, 62)
    prefs = ["CBT", "anxiety", "video calls", "evenings"]
    for i, pr in enumerate(prefs):
        s.append(f'<g class="{["f", "f2", "f3", "f"][i]}">' + tag(px - 46 + (i % 2) * 96, py - 52 + (i // 2) * 28, pr, dark=False) + "</g>")
    s.append(label(iso, 164, 60, 60, "therapist profiles", dy=-56))
    s.append(label(iso, 200, 140, 20, "best matches", dy=40, dx=40, dark=False))
    return "".join(s), ""


# ------------------------------------------------------------------ 09 CycleIQ
def scene_cycleiq(hour_revenue: list[float]):
    iso = Iso(300, 226)
    s = [platform(iso, 250, 210)]
    mx = max(hour_revenue)
    top = sorted(range(24), key=lambda h: hour_revenue[h], reverse=True)[:3]
    s.append(iso.cyl(34, 30, 0, 20, 52, SLATE, grad="cy-slate"))
    s.append(iso.cyl(34, 30, 52, 20, 4, PEACH, grad="cy-peach"))
    s.append(iso.path([(54, 40, 30), (70, 70, 20)], CORAL, 2.2, cls="flow"))
    for hr in range(24):
        h = 6 + 100 * hour_revenue[hr] / mx
        col = CORAL if hr in top else (NAVY if hr % 2 else SLATE)
        s.append(iso.box(18 + hr * 9.2, 120, 0, 7, 18, h, col))
    s.append(iso.line((18, 146, 0.5), (240, 146, 0.5), SLATE, 1.2))
    for hr in (0, 6, 12, 18, 23):
        px, py = iso.p(22 + hr * 9.2, 152, 0)
        s.append(text(px - 4, py + 12, f"{hr:02d}h", size=10, fill=SLATE, weight=600, family=MONO))
    donut = (f'<circle cx="50" cy="44" r="24" fill="none" stroke="{PEACH}" stroke-width="12"/>'
             f'<circle cx="50" cy="44" r="24" fill="none" stroke="{CORAL}" stroke-width="12" stroke-dasharray="122 151" '
             f'transform="rotate(-90 50 44)"/><text x="50" y="48" font-size="11" fill="{PAPER}" text-anchor="middle" font-weight="700">81%</text>')
    s.append(monitor(iso, 156, 22, 0, 98, 80, donut))
    bike = (f'<g class="ride"><circle cx="-12" cy="0" r="9" fill="none" stroke="{NAVY}" stroke-width="2.6"/>'
            f'<circle cx="12" cy="0" r="9" fill="none" stroke="{NAVY}" stroke-width="2.6"/>'
            f'<path d="M-12,0 L-3,-14 L9,-14 L12,0 M-3,-14 L0,0 L9,-14 M-5,-18 h6 M9,-14 l2,-6 h4" fill="none" stroke="{CORAL}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    bx, by = iso.p(30, 200, 0)
    s.append(f'<g transform="translate({fmt(bx)},{fmt(by - 12)})">{bike}</g>')
    s.append(label(iso, 34, 30, 66, "MySQL", dy=-18, dark=False))
    px, py = iso.p(18 + top[0] * 9.2, 120, 110)
    s.append(tag(px + 74, py + 6, "evening peak"))
    s.append(label(iso, 205, 22, 112, "Power BI", dy=-20, dark=False, dx=10))
    return "".join(s), ""


# ------------------------------------------------------------------ 10 EV registrations
def scene_ev(models: list[tuple[str, int]]):
    iso = Iso(290, 236)
    s = [platform(iso, grid=False)]
    tiles = [(0, 0, 115, 115, "#EFE9DF"), (115, 0, 115, 115, PAPER), (0, 115, 115, 115, PAPER), (115, 115, 115, 115, "#F3EEE6")]
    for x, y, w, d, c in tiles:
        s.append(iso.tile(x, y, 0.3, w, d, c, stroke=LINE))
    road = iso.path([(0, 140, .6), (100, 140, .6), (120, 120, .6), (230, 120, .6)], "#D8CFC1", 7)
    s.append(road)
    mx = max(v for _, v in models)
    spots = [(70, 60), (150, 70), (60, 170), (160, 160), (196, 34)]
    for i, ((name, v), (x, y)) in enumerate(zip(models, spots)):
        h = 14 + 120 * v / mx
        s.append(iso.box(x, y, 0, 18, 18, h, CORAL if i == 0 else (NAVY if i % 2 else SLATE)))
        px, py = iso.p(x + 9, y + 9, h)
        s.append(text(px, py - 10, f"{v:,}", size=10.5, fill=INK, weight=700, anchor="middle", family=MONO))
    for (x, y) in ((40, 210), (210, 90)):
        px, py = iso.p(x, y, 0)
        s.append(f'<g class="pulse"><path d="M{fmt(px)},{fmt(py)} c-8,-12 -12,-16 -12,-22 a12,12 0 0 1 24,0 c0,6 -4,10 -12,22 z" fill="{GREEN}"/>'
                 f'<path d="M{fmt(px + 1)},{fmt(py - 30)} l-5,8 h5 l-2,7 l6,-9 h-5 z" fill="#fff"/></g>')
    car = iso.box(96, 128, 0, 30, 16, 10, SKY) + iso.box(102, 128, 10, 16, 16, 8, shade(SKY, 1.1))
    s.append(f'<g class="drive">{car}</g>')
    s.append(label(iso, 79, 69, 140, f"{models[0][0].title()}", dy=-26, dx=0))
    s.append(label(iso, 230, 230, 0, "Washington State registrations", dy=40, dark=False, dx=-60))
    return "".join(s), ""


# ------------------------------------------------------------------ 11 3D human reconstruction
def humanoid(cx, cy, scale, mode, color=NAVY):
    """Front-facing figure drawn in screen space: 'photo', 'points', 'mesh' or 'rig'."""
    sc = scale
    pts = [(0, -60), (-14, -44), (14, -44), (-20, -20), (20, -20), (-12, 4), (12, 4), (-10, 32), (10, 32), (0, -44), (0, -4)]
    P = lambda i: (cx + pts[i][0] * sc, cy + pts[i][1] * sc)   # noqa: E731
    if mode == "points":
        import random
        rnd = random.Random(3)
        dots = []
        for _ in range(70):
            a, b = rnd.random(), rnd.random()
            seg = rnd.choice([(0, 9), (9, 10), (1, 3), (2, 4), (10, 5), (10, 6), (5, 7), (6, 8), (1, 2)])
            (x1, y1), (x2, y2) = P(seg[0]), P(seg[1])
            dots.append(f'<circle cx="{fmt(x1 + (x2 - x1) * a + (b - .5) * 8 * sc)}" cy="{fmt(y1 + (y2 - y1) * a + (rnd.random() - .5) * 6 * sc)}" r="1.6" fill="{color}"/>')
        hx, hy = P(0)
        dots += [f'<circle cx="{fmt(hx + 7 * sc * math.cos(t))}" cy="{fmt(hy + 8 * sc * math.sin(t))}" r="1.6" fill="{color}"/>'
                 for t in [i * math.pi / 6 for i in range(12)]]
        return "".join(dots)
    if mode == "photo":
        hx, hy = P(0)
        return (f'<circle cx="{fmt(hx)}" cy="{fmt(hy)}" r="{fmt(9 * sc)}" fill="{color}"/>'
                f'<path d="M{fmt(cx - 18 * sc)},{fmt(cy + 4 * sc)} q0,-46 {fmt(18 * sc)},-46 q{fmt(18 * sc)},0 {fmt(18 * sc)},46 z" fill="{color}"/>')
    lines = [(0, 9), (9, 10), (1, 2), (1, 3), (2, 4), (10, 5), (10, 6), (5, 7), (6, 8), (5, 6)]
    if mode == "mesh":
        tris = [(0, 1, 2), (1, 2, 10), (1, 3, 10), (2, 4, 10), (10, 5, 6), (5, 7, 6), (6, 8, 7)]
        out = "".join(f'<polygon points="{" ".join(f"{fmt(P(i)[0])},{fmt(P(i)[1])}" for i in t)}" fill="{mix(color, PAPER, .55)}" '
                      f'stroke="{color}" stroke-width="1.4" stroke-linejoin="round"/>' for t in tris)
        hx, hy = P(0)
        return out + f'<circle cx="{fmt(hx)}" cy="{fmt(hy - 4 * sc)}" r="{fmt(8 * sc)}" fill="{mix(color, PAPER, .55)}" stroke="{color}" stroke-width="1.4"/>'
    out = "".join(f'<line x1="{fmt(P(a)[0])}" y1="{fmt(P(a)[1])}" x2="{fmt(P(b)[0])}" y2="{fmt(P(b)[1])}" stroke="{color}" '
                  f'stroke-width="3" stroke-linecap="round"/>' for a, b in lines)
    out += "".join(f'<circle cx="{fmt(P(i)[0])}" cy="{fmt(P(i)[1])}" r="3.4" fill="{CORAL}"/>' for i in range(11))
    return out


def scene_recon():
    iso = Iso(292, 196, 1.12)
    s = [platform(iso, 250, 130)]
    stations = [(14, 46), (74, 46), (134, 46), (194, 46)]
    for i, (x, y) in enumerate(stations):
        s.append(iso.box(x, y, 0, 42, 42, 10, CORAL if i == 3 else NAVY))
    for i in range(3):
        a, b = stations[i], stations[i + 1]
        s.append(iso.path([(a[0] + 42, a[1] + 21, 6), (b[0], b[1] + 21, 6)], CORAL, 2.4, cls="flow"))
    modes = ["photo", "points", "mesh", "rig"]
    for i, ((x, y), m) in enumerate(zip(stations, modes)):
        px, py = iso.p(x + 21, y + 21, 10)
        if m == "photo":
            fig = (f'<rect x="{fmt(px - 27)}" y="{fmt(py - 98)}" width="54" height="74" rx="4" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>'
                   + humanoid(px, py - 44, 0.66, "photo", SLATE))
        else:
            fig = humanoid(px, py - 54, 0.86, m)
        s.append(float_group(f"<g>{fig}</g>", ["f", "f2", "f3", "f"][i]))
        bx, by = iso.p(x + 42, y + 42, 5)
        s.append(f'<circle cx="{fmt(bx - 14)}" cy="{fmt(by - 2)}" r="11" fill="{PAPER}" stroke="{NAVY}" stroke-width="1.5"/>'
                 + text(bx - 14, by + 2.5, str(i + 1), size=12, fill=NAVY, weight=800, anchor="middle"))
    px, py = iso.p(236, 67, 10)
    s.append(f'<g class="f2">' + Iso(px + 58, py - 92, .8).box(-14, -14, 0, 28, 28, 28, PEACH) + "</g>")
    s.append(text(px + 58, py - 56, "GLB · FBX", size=11, fill=INK, weight=700, anchor="middle", family=MONO))
    s.append(label(iso, 125, 130, 0, "photos → mesh → clean-up → rigged character", dy=56, dark=True))
    return "".join(s), ""

# ------------------------------------------------------------------ 12 Dream home visualiser
def _wall(iso: Iso, x, y, w, d, H, dur=9.0) -> str:
    """A wall box whose height grows from the floor plan, holds, then sinks back."""
    t, l, r = "#FFFFFF", "#ECE6DC", "#D6CDBF"
    out = []

    def anim(pts_fn):
        flat, full = pts_fn(0.6), pts_fn(H)
        return (f'<animate attributeName="points" dur="{dur}s" repeatCount="indefinite" '
                f'values="{flat};{flat};{full};{full};{flat}" keyTimes="0;.12;.4;.85;1"/>')

    left = lambda h: iso.pts((x, y + d, 0), (x + w, y + d, 0), (x + w, y + d, h), (x, y + d, h))   # noqa: E731
    right = lambda h: iso.pts((x + w, y, 0), (x + w, y + d, 0), (x + w, y + d, h), (x + w, y, h))  # noqa: E731
    top = lambda h: iso.pts((x, y, h), (x + w, y, h), (x + w, y + d, h), (x, y + d, h))            # noqa: E731
    out.append(f'<polygon points="{left(H)}" fill="{l}">{anim(left)}</polygon>')
    out.append(f'<polygon points="{right(H)}" fill="{r}">{anim(right)}</polygon>')
    out.append(f'<polygon points="{top(H)}" fill="{t}">{anim(top)}</polygon>')
    return "".join(out)


def scene_home():
    iso = Iso(290, 228)
    s = [platform(iso, 240, 240, grid=False)]
    s.append(iso.tile(20, 20, 0.4, 200, 200, "#F1EBE1"))
    s.append(iso.tile(20, 20, 0.6, 110, 120, PEACH, opacity=".35"))
    s.append(iso.tile(130, 20, 0.6, 90, 200, "#C9D5EC", opacity=".45"))
    walls = [  # (x, y, w, d) – thickness 6
        (20, 20, 200, 6), (20, 20, 6, 200), (20, 214, 80, 6), (130, 214, 90, 6), (214, 20, 6, 200),
        (130, 20, 6, 70), (130, 120, 6, 100), (20, 140, 60, 6), (100, 140, 36, 6),
    ]
    order = sorted(walls, key=lambda w: (w[0] + w[2]) + (w[1] + w[3]))
    for (x, y, w, d) in order:
        s.append(_wall(iso, x, y, w, d, 54))
    s.append(iso.box(40, 40, 0, 44, 22, 14, CORAL))
    s.append(iso.box(150, 60, 0, 44, 44, 10, NAVY))
    s.append(iso.box(160, 170, 0, 30, 30, 26, PEACH))
    cam = (f'<g class="walk"><circle r="8" fill="{CORAL}"/><path d="M6,-4 L22,-12 L22,12 L6,4 Z" fill="{CORAL}" opacity=".35"/>'
           f'<circle r="3" fill="#fff"/></g>')
    cx, cy = iso.p(70, 180, 2)
    s.append(f'<g transform="translate({fmt(cx)},{fmt(cy)})">{cam}</g>')
    s.append(label(iso, 20, 220, 0, "2D floor plan", dy=36, dx=-36, dark=False))
    s.append(label(iso, 120, 20, 60, "3D walls + openings", dy=-30))
    s.append(label(iso, 220, 120, 0, "walkthrough · 4K render", dy=46, dx=40, dark=False))
    return "".join(s), ""


# ------------------------------------------------------------------ 13 Ray tracer
def scene_ray():
    iso = Iso(300, 236)
    s = [platform(iso)]
    defs = "".join(sphere_grad(i, c) for i, c in (("rt-red", "#C80000"), ("rt-green", "#00C800"),
                                                  ("rt-purple", "#C800FA"), ("rt-cyan", "#00E0E0")))
    s.append(iso.box(20, 160, 0, 30, 30, 26, NAVY))
    s.append(iso.cyl(50, 175, 13, 6, 0.1, CORAL))
    px, py = iso.p(50, 175, 13)
    s.append(f'<circle cx="{fmt(px)}" cy="{fmt(py)}" r="7" fill="{CORAL}"/><circle cx="{fmt(px)}" cy="{fmt(py)}" r="3" fill="#fff"/>')
    gx, gy, gz = 90, 120, 10
    grid = iso.box(gx, gy, gz, 4, 70, 70, SLATE, opacity=".35")
    g2 = "".join(iso.line((gx + 4, gy + j * 10, gz), (gx + 4, gy + j * 10, gz + 70), NAVY, .8, opacity=".6") for j in range(8))
    g2 += "".join(iso.line((gx + 4, gy, gz + k * 10), (gx + 4, gy + 70, gz + k * 10), NAVY, .8, opacity=".6") for k in range(8))
    s.append(grid + g2)
    spheres = [(150, 80, 44, 30, "rt-red"), (190, 150, 26, 18, "rt-green"), (170, 120, 70, 16, "rt-purple"), (210, 70, 40, 16, "rt-cyan")]
    for (x, y, z, r, g) in spheres:
        s.append(iso.path([(50, 175, 13), (gx + 4, (y + 150) / 2, gz + 35), (x, y, z)], CORAL, 1.8, cls="flow", opacity=".85"))
    for (x, y, z, r, g) in sorted(spheres, key=lambda q: q[0] + q[1]):
        s.append(iso.sphere(x, y, z, r, g))
    lx, ly = iso.p(60, 20, 150)
    s.append(f'<g class="pulse"><circle cx="{fmt(lx)}" cy="{fmt(ly)}" r="22" fill="{PEACH}" opacity=".45"/></g>'
             f'<circle cx="{fmt(lx)}" cy="{fmt(ly)}" r="10" fill="{PEACH}"/>')
    s.append(iso.line((60, 20, 150), (150, 80, 74), PEACH, 1.6, dash="3 5", opacity=".9"))
    s.append(label(iso, 35, 175, 30, "camera", dy=-30, dark=False, dx=-16))
    s.append(label(iso, 92, 155, 84, "pixel grid", dy=-22))
    s.append(label(iso, 60, 20, 150, "point light", dy=-34, dark=False))
    s.append(label(iso, 200, 150, 10, "ray–sphere hits · N·L shading", dy=52, dx=28))
    return "".join(s), defs


# ------------------------------------------------------------------ 14 Last biscuit
def scene_biscuit():
    iso = Iso(290, 236)
    s = [platform(iso)]
    bands = lambda x, y, z: "".join(iso.disc(x, y, z + h, 30, "none", stroke=shade(PEACH, .65)) for h in (14, 44))   # noqa: E731
    for (x, y, n, label_txt) in ((56, 104, 6, "6"), (150, 40, 8, "8")):
        s.append(iso.cyl(x, y, 0, 30, 60, PEACH, grad="cy-peach"))
        s.append(bands(x, y, 0))
        for i in range(min(n, 5)):
            a = i * 2 * math.pi / 5
            s.append(iso.cyl(x + 12 * math.cos(a), y + 12 * math.sin(a), 60, 7, 3, "#C98A4B", top="#E0A868"))
        px, py = iso.p(x, y, 64)
        s.append(f'<g class="f2"><circle cx="{fmt(px)}" cy="{fmt(py - 40)}" r="16" fill="{NAVY}"/>'
                 + text(px, py - 34, label_txt, size=16, fill=PAPER, weight=700, anchor="middle", family=MONO) + "</g>")
    p1, p2 = (96, 200), (206, 150)
    s.append(pawn(iso, *p1, NAVY, s=1.1))
    s.append(pawn(iso, *p2, CORAL, s=1.1))
    ax, ay = iso.p(150, 40, 64)
    bx, by = iso.p(*p1, 50)
    s.append(f'<g><ellipse rx="7" ry="4" fill="#E0A868" stroke="#C98A4B" stroke-width="1.5"/>'
             f'<animateMotion dur="3.2s" repeatCount="indefinite" path="M{fmt(ax)},{fmt(ay)} Q{fmt((ax + bx) / 2)},{fmt(min(ay, by) - 80)} {fmt(bx)},{fmt(by)}"/></g>')
    s.append(label(iso, 56, 104, 64, "barrel one", dy=-70, dark=False, dx=-58))
    s.append(label(iso, 150, 40, 64, "barrel two", dy=-70, dark=False, dx=58))
    s.append(label(iso, p1[0], p1[1], 0, "player 1", dy=38, dx=-20))
    s.append(label(iso, p2[0], p2[1], 0, "player 2", dy=38, dx=24))
    return "".join(s), ""


# ------------------------------------------------------------------ 15 Hydrostatic bearing
def scene_bearing():
    iso = Iso(290, 230)
    s = [platform(iso)]
    cx, cy = 110, 120
    s.append(iso.cyl(cx, cy, 0, 72, 22, SLATE, grad="cy-slate"))
    s.append(iso.disc(cx, cy, 22.2, 30, INK))
    s.append(iso.disc(cx, cy, 22.4, 26, CORAL, opacity=".55", cls="glow"))
    s.append(f'<g class="glow">{iso.disc(cx, cy, 25, 70, PEACH, opacity=".55")}</g>')
    for i in range(6):
        a = i * math.pi / 3
        x, y = cx + 48 * math.cos(a), cy + 48 * math.sin(a)
        s.append(f'<g class="pulse{["", "2", "3"][i % 3]}">{iso.line((x, y, 26), (x, y, 44), CORAL, 2.4)}'
                 f'{iso.path([(x - 3, y + 3, 38), (x, y, 45), (x + 3, y - 3, 38)], CORAL, 2.4)}</g>')
    s.append(iso.cyl(cx, cy, 46, 66, 26, NAVY, grad="cy-navy"))
    s.append(iso.cyl(cx, cy, 72, 20, 70, NAVY, grad="cy-navy"))
    rx, ry = iso.ellipse_r(66)
    tx, ty = iso.p(cx, cy, 72)
    s.append(f'<circle r="5" fill="{PEACH}"><animateMotion dur="2.4s" repeatCount="indefinite" '
             f'path="M{fmt(tx - rx)},{fmt(ty)} A{fmt(rx)},{fmt(ry)} 0 1 0 {fmt(tx + rx)},{fmt(ty)} A{fmt(rx)},{fmt(ry)} 0 1 0 {fmt(tx - rx)},{fmt(ty)}"/></circle>')
    s.append(iso.box(cx - 8, cy + 66, 4, 16, 50, 14, PEACH))
    s.append(iso.path([(cx, cy + 116, 11), (cx, cy + 40, 11)], WATER, 3, cls="flow"))
    dots = "".join(f'<circle cx="{fmt(14 + i * 11)}" cy="{fmt(60 - 46 * math.exp(-i / 3.2) - (i % 3) * 2)}" r="3" '
                   f'fill="{CORAL if i > 6 else PEACH}"/>' for i in range(8))
    s.append(monitor(iso, 168, 20, 0, 100, 74, f'<path d="M10,64 H92 M10,64 V10" stroke="#3A4070" stroke-width="1.5"/>{dots}', stand=True))
    s.append(label(iso, cx, cy + 116, 18, "oil in (Q, μ)", dy=26, dx=-34, dark=False))
    s.append(label(iso, cx, cy, 142, "load W", dy=-14))
    s.append(label(iso, cx + 60, cy + 10, 30, "film h · recess R₀ · step R", dy=34, dx=74, dark=False))
    s.append(label(iso, 218, 20, 120, "random search vs annealing", dy=-24, dx=-14))
    return "".join(s), ""


# ------------------------------------------------------------------ 16 Dam safety system
def scene_dam():
    iso = Iso(300, 226)
    s = [platform(iso, 240, 240, grid=False)]
    s.append(iso.tile(0, 0, 0.2, 240, 110, "#D8E2F3"))
    s.append(iso.tile(0, 150, 0.2, 240, 90, "#E3ECD9"))
    dur = 10
    wx, wy, ww, wd = 0, 6, 240, 104

    def water(h):
        return (iso.pts((wx, wy + wd, 0), (wx + ww, wy + wd, 0), (wx + ww, wy + wd, h), (wx, wy + wd, h)),
                iso.pts((wx, wy, h), (wx + ww, wy, h), (wx + ww, wy + wd, h), (wx, wy + wd, h)))
    lo, mid, hi = water(22), water(46), water(70)
    kt = "0;.3;.55;.7;.9;1"
    s.append(f'<polygon points="{lo[0]}" fill="{shade(WATER, .85)}" opacity=".9"><animate attributeName="points" dur="{dur}s" repeatCount="indefinite" '
             f'values="{lo[0]};{mid[0]};{hi[0]};{hi[0]};{mid[0]};{lo[0]}" keyTimes="{kt}"/></polygon>')
    s.append(f'<polygon points="{lo[1]}" fill="{WATER}" opacity=".8"><animate attributeName="points" dur="{dur}s" repeatCount="indefinite" '
             f'values="{lo[1]};{mid[1]};{hi[1]};{hi[1]};{mid[1]};{lo[1]}" keyTimes="{kt}"/></polygon>')
    s.append(iso.box(0, 110, 0, 240, 26, 84, "#DCD6CC", top="#F2EEE7", left="#E2DBD0", right="#C9C1B4"))
    s.append(f'<g transform="{iso.m_left(0, 136, 84)}">' + "".join(
        f'<rect x="{10 + i * 26}" y="10" width="14" height="62" rx="2" fill="#CFC7BA"/>' for i in range(9)) + "</g>")
    gx = 150
    gate_closed = iso.pts((gx, 110, 70), (gx + 30, 110, 70), (gx + 30, 110, 84), (gx, 110, 84))
    gate_open = iso.pts((gx, 110, 94), (gx + 30, 110, 94), (gx + 30, 110, 108), (gx, 110, 108))
    s.append(f'<polygon points="{gate_closed}" fill="{CORAL}"><animate attributeName="points" dur="{dur}s" repeatCount="indefinite" '
             f'values="{gate_closed};{gate_closed};{gate_open};{gate_open};{gate_closed};{gate_closed}" keyTimes="{kt}"/></polygon>')
    spill = iso.path([(gx + 15, 120, 70), (gx + 15, 140, 30), (gx + 15, 190, 2)], WATER, 6, cls="flow")
    s.append(f'<g opacity="0">{spill}<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" '
             f'values="0;0;1;1;0;0" keyTimes="{kt}"/></g>')
    s.append(iso.box(40, 170, 0, 56, 44, 40, NAVY))
    tx, ty = iso.p(40, 214, 40)
    turbine = (f'<g transform="{iso.m_left(40, 214, 40)}"><g class="spin" style="animation-duration:1.8s">'
               + "".join(f'<rect x="26" y="7" width="4" height="12" rx="2" fill="{PEACH}" transform="rotate({a} 28 20)"/>' for a in range(0, 360, 60))
               + f'</g><circle cx="28" cy="20" r="4" fill="{CORAL}"/></g>')
    s.append(turbine)
    s.append(iso.path([(96, 190, 20), (140, 200, 20)], PEACH, 2.4, cls="flow"))
    px, py = iso.p(206, 196, 0)
    gauge = (f'<g transform="translate({fmt(px)},{fmt(py - 92)})"><rect x="-26" y="0" width="52" height="92" rx="8" fill="{INK}"/>'
             f'<rect x="-8" y="10" width="16" height="72" rx="3" fill="#2C3260"/>'
             f'<rect x="-8" y="62" width="16" height="20" rx="3" fill="{WATER}"><animate attributeName="y" dur="{dur}s" repeatCount="indefinite" values="62;44;22;22;44;62" keyTimes="{kt}"/>'
             f'<animate attributeName="height" dur="{dur}s" repeatCount="indefinite" values="20;38;60;60;38;20" keyTimes="{kt}"/></rect>'
             f'<line x1="-14" y1="24" x2="14" y2="24" stroke="{CORAL}" stroke-width="2"/><line x1="-14" y1="74" x2="14" y2="74" stroke="{PEACH}" stroke-width="2"/>'
             f'<text x="0" y="-6" font-size="9.5" fill="{INK}" text-anchor="middle" font-weight="700" letter-spacing="1">LEVEL</text></g>')
    s.append(gauge)
    s.append(label(iso, 230, 30, 70, "reservoir", dy=-10, dark=False, dx=20))
    s.append(label(iso, gx + 15, 110, 112, "spillway opens > 5,000 L", dy=-30, dx=-40))
    s.append(label(iso, 68, 214, 0, "turbine 0–100 RPM", dy=40, dx=-30, dark=False))
    s.append(label(iso, 206, 196, 0, "gates close < 500 L", dy=22, dx=10))
    return "".join(s), ""


# ------------------------------------------------------------------ hero desk
def scene_hero(ox=870, oy=250):
    iso = Iso(ox, oy, 1.0)
    s = [platform(iso, 250, 250)]
    s.append(iso.tile(30, 40, 0.4, 190, 150, BLUSH, opacity=".8"))
    # desk: four legs, then the top
    for (lx, ly) in ((44, 64), (180, 64), (44, 140), (180, 140)):
        s.append(iso.box(lx, ly, 0, 8, 8, 44, shade(NAVY, .8)))
    s.append(iso.box(36, 56, 44, 156, 96, 8, NAVY))
    code = "".join(f'<rect x="{12 + (i % 3) * 8}" y="{12 + i * 9}" width="{w}" height="4" rx="2" fill="{c}"/>'
                   for i, (w, c) in enumerate(((40, CORAL), (64, PEACH), (52, "#8F95BF"), (30, CORAL), (70, "#8F95BF"),
                                               (46, PEACH), (58, "#8F95BF"))))
    chart = (f'<polyline points="108,74 120,62 132,66 144,48 156,52 168,34" fill="none" stroke="{CORAL}" stroke-width="3" '
             f'stroke-linecap="round" stroke-linejoin="round"/><circle cx="168" cy="34" r="4" fill="{PEACH}" class="blink"/>'
             f'<rect x="58" y="69" width="6" height="9" fill="{PEACH}" class="blink"/>')
    s.append(monitor(iso, 56, 70, 52, 180, 100, code + chart))
    s.append(iso.box(70, 112, 52, 70, 26, 3, PAPER, left="#E2DBCF", right="#D2C9BA"))
    s.append(iso.cyl(168, 124, 52, 8, 14, CORAL, grad="cy-coral"))
    # plant on the floor
    s.append(iso.cyl(26, 214, 0, 15, 26, PEACH, grad="cy-peach"))
    px, py = iso.p(26, 214, 26)
    for (dx, dy, rr, col) in ((-7, -10, 10, GREEN), (8, -16, 9, shade(GREEN, 1.25)), (1, -28, 8, GREEN)):
        s.append(f'<ellipse cx="{fmt(px + dx)}" cy="{fmt(py + dy)}" rx="{rr}" ry="{rr * 1.45:.1f}" fill="{col}" '
                 f'transform="rotate({dx * 3} {fmt(px + dx)} {fmt(py + dy)})"/>')
    icons = {
        "shield": f'<path d="M0,-11 L9,-7 L9,1 C9,7 4,11 0,13 C-4,11 -9,7 -9,1 L-9,-7 Z" fill="{PAPER}"/>',
        "bars": f'<rect x="-9" y="0" width="5" height="9" fill="{PAPER}"/><rect x="-2" y="-6" width="5" height="15" fill="{PAPER}"/><rect x="5" y="-11" width="5" height="20" fill="{PAPER}"/>',
        "sphere": f'<circle r="9" fill="none" stroke="{PAPER}" stroke-width="2.4"/><ellipse rx="9" ry="3.4" fill="none" stroke="{PAPER}" stroke-width="1.6"/>',
        "net": f'<circle cx="-7" cy="5" r="3" fill="{PAPER}"/><circle cx="7" cy="5" r="3" fill="{PAPER}"/><circle cx="0" cy="-7" r="3" fill="{PAPER}"/>'
               f'<path d="M-7,5 L0,-7 L7,5 Z" fill="none" stroke="{PAPER}" stroke-width="1.6"/>',
        "house": f'<path d="M-10,1 L0,-9 L10,1 M-7,-1 V9 H7 V-1" fill="none" stroke="{PAPER}" stroke-width="2.4" stroke-linejoin="round"/>',
    }
    floaters = [(-30, 20, 150, CORAL, "shield", "f"), (215, -5, 140, NAVY, "bars", "f2"), (250, 120, 112, PEACH, "sphere", "f3"),
                (110, -40, 178, SLATE, "net", "f2"), (-60, 150, 105, GREEN, "house", "f")]
    for (x, y, z, col, ic, cls) in floaters:
        cube = iso.box(x, y, z, 30, 30, 30, col)
        cx, cy = iso.p(x + 15, y + 15, z + 30)
        icon = f'<g transform="translate({fmt(cx)},{fmt(cy)}) scale(1,.62)">{icons[ic]}</g>'
        s.append(f'<g class="{cls}">{cube}{icon}</g>')
    return "".join(s), ""
