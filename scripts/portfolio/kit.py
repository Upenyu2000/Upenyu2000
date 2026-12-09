"""Drawing kit for the portfolio artwork: palette, isometric primitives, text and terminals.

Everything is plain SVG with CSS / SMIL animation, so the files render on a GitHub profile
(no JavaScript, no external fonts or images).
"""
from __future__ import annotations

import colorsys
import math
from xml.sax.saxutils import escape

# ---------------------------------------------------------------- palette
CREAM = "#F7F5F1"
PAPER = "#FFFFFF"
NAVY = "#2F355C"
INK = "#1A1E40"
SLATE = "#485273"
FADE = "#6B6F80"
CORAL = "#E7472B"
CORAL_D = "#C73D1D"
PEACH = "#F6BD8F"
BLUSH = "#FBE3D3"
LINE = "#E6E0D6"
GREEN = "#3E863D"
SKY = "#7FA6DA"
WATER = "#5C86C9"

BODY = "Inter, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
SANS = BODY
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'DejaVu Sans Mono', 'Liberation Mono', monospace"
TYPE = "'Courier Prime', 'Courier New', Courier, monospace"   # typewriter face for the logo


def mono_width(s: str, size: float, ls: float = 0.0) -> float:
    return len(s) * (0.6 * size + ls)

COS = math.cos(math.radians(30))
SIN = 0.5


# ---------------------------------------------------------------- colour helpers
def _rgb(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _hex(rgb: tuple[float, float, float]) -> str:
    return "#" + "".join(f"{max(0, min(255, round(c * 255))):02X}" for c in rgb)


def shade(hex_color: str, factor: float) -> str:
    """factor > 1 lightens, < 1 darkens (in HLS lightness)."""
    r, g, b = _rgb(hex_color)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    l = max(0.0, min(1.0, l * factor if factor < 1 else l + (1 - l) * (factor - 1)))
    return _hex(colorsys.hls_to_rgb(h, l, s))


def mix(a: str, b: str, t: float) -> str:
    ra, rb = _rgb(a), _rgb(b)
    return _hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))


def faces(color: str) -> tuple[str, str, str]:
    """top, left (front-left) and right (front-right) face colours for an isometric solid."""
    return shade(color, 1.28), color, shade(color, 0.74)


def fmt(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- isometric canvas
class Iso:
    """World (x, y, z) -> screen. +x runs down-right, +y down-left, +z up."""

    def __init__(self, ox: float, oy: float, k: float = 1.0):
        self.ox, self.oy, self.k = ox, oy, k

    def p(self, x: float, y: float, z: float = 0.0) -> tuple[float, float]:
        return (self.ox + (x - y) * COS * self.k, self.oy + ((x + y) * SIN - z) * self.k)

    def pts(self, *coords: tuple[float, float, float]) -> str:
        return " ".join(f"{fmt(a)},{fmt(b)}" for a, b in (self.p(*c) for c in coords))

    # -- solids
    def box(self, x, y, z, w, d, h, color, *, cls="", stroke=None, top=None, left=None, right=None,
            opacity=None, rx=False) -> str:
        t, l, r = faces(color)
        t, l, r = top or t, left or l, right or r
        st = f' stroke="{stroke}" stroke-width="1" stroke-linejoin="round"' if stroke else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        c = f' class="{cls}"' if cls else ""
        return (
            f"<g{c}{op}>"
            f'<polygon points="{self.pts((x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h))}" fill="{l}"{st}/>'
            f'<polygon points="{self.pts((x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h))}" fill="{r}"{st}/>'
            f'<polygon points="{self.pts((x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h))}" fill="{t}"{st}/>'
            "</g>"
        )

    def tile(self, x, y, z, w, d, fill, *, stroke=None, cls="", opacity=None, sw=1) -> str:
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        c = f' class="{cls}"' if cls else ""
        return f'<polygon{c} points="{self.pts((x, y, z), (x + w, y, z), (x + w, y + d, z), (x, y + d, z))}" fill="{fill}"{st}{op}/>'

    def ellipse_r(self, r: float) -> tuple[float, float]:
        return r * self.k * COS * math.sqrt(2), r * self.k * SIN * math.sqrt(2)

    def disc(self, x, y, z, r, fill, *, stroke=None, cls="", opacity=None) -> str:
        cx, cy = self.p(x, y, z)
        rx, ry = self.ellipse_r(r)
        st = f' stroke="{stroke}" stroke-width="1"' if stroke else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        c = f' class="{cls}"' if cls else ""
        return f'<ellipse{c} cx="{fmt(cx)}" cy="{fmt(cy)}" rx="{fmt(rx)}" ry="{fmt(ry)}" fill="{fill}"{st}{op}/>'

    def cyl(self, x, y, z, r, h, color, *, cls="", top=None, grad=None, opacity=None) -> str:
        cx, cyt = self.p(x, y, z + h)
        _, cyb = self.p(x, y, z)
        rx, ry = self.ellipse_r(r)
        side = f"url(#{grad})" if grad else color
        t = top or shade(color, 1.3)
        op = f' opacity="{opacity}"' if opacity is not None else ""
        c = f' class="{cls}"' if cls else ""
        return (
            f"<g{c}{op}>"
            f'<path d="M{fmt(cx - rx)},{fmt(cyt)} L{fmt(cx - rx)},{fmt(cyb)} A{fmt(rx)},{fmt(ry)} 0 0 0 {fmt(cx + rx)},{fmt(cyb)} '
            f'L{fmt(cx + rx)},{fmt(cyt)} Z" fill="{side}"/>'
            f'<ellipse cx="{fmt(cx)}" cy="{fmt(cyt)}" rx="{fmt(rx)}" ry="{fmt(ry)}" fill="{t}"/>'
            "</g>"
        )

    def sphere(self, x, y, z, r, grad_id, *, cls="") -> str:
        cx, cy = self.p(x, y, z)
        c = f' class="{cls}"' if cls else ""
        rr = r * self.k
        return (f'<g{c}><ellipse cx="{fmt(cx)}" cy="{fmt(cy + rr * 0.95)}" rx="{fmt(rr * 0.8)}" ry="{fmt(rr * 0.28)}" fill="{INK}" opacity=".12"/>'
                f'<circle cx="{fmt(cx)}" cy="{fmt(cy)}" r="{fmt(rr)}" fill="url(#{grad_id})"/></g>')

    def line(self, a, b, color, width=2, *, cls="", dash=None, opacity=None) -> str:
        (x1, y1), (x2, y2) = self.p(*a), self.p(*b)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        c = f' class="{cls}"' if cls else ""
        return (f'<line{c} x1="{fmt(x1)}" y1="{fmt(y1)}" x2="{fmt(x2)}" y2="{fmt(y2)}" stroke="{color}" '
                f'stroke-width="{width}" stroke-linecap="round"{d}{op}/>')

    def path(self, coords, color, width=2.5, *, cls="", dash=None, opacity=None, fill="none") -> str:
        pts = [self.p(*c) for c in coords]
        d = "M" + " L".join(f"{fmt(a)},{fmt(b)}" for a, b in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        c = f' class="{cls}"' if cls else ""
        return (f'<path{c} d="{d}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" '
                f'stroke-linejoin="round"{da}{op}/>')

    # -- matrices that map a flat 2D drawing (u right, v down) onto a face of the world
    def m_left(self, x, y, z) -> str:      # plane y = const, faces down-left
        sx, sy = self.p(x, y, z)
        return f"matrix({fmt(COS * self.k)} {fmt(SIN * self.k)} 0 {fmt(self.k)} {fmt(sx)} {fmt(sy)})"

    def m_right(self, x, y, z) -> str:     # plane x = const, faces down-right (u runs towards -y)
        sx, sy = self.p(x, y, z)
        return f"matrix({fmt(COS * self.k)} {fmt(-SIN * self.k)} 0 {fmt(self.k)} {fmt(sx)} {fmt(sy)})"

    def m_top(self, x, y, z) -> str:       # plane z = const (u along +x, v along +y)
        sx, sy = self.p(x, y, z)
        return f"matrix({fmt(COS * self.k)} {fmt(SIN * self.k)} {fmt(-COS * self.k)} {fmt(SIN * self.k)} {fmt(sx)} {fmt(sy)})"


# ---------------------------------------------------------------- shared <defs> and CSS
def sphere_grad(gid: str, color: str) -> str:
    return (f'<radialGradient id="{gid}" cx="35%" cy="32%" r="70%">'
            f'<stop offset="0" stop-color="{shade(color, 1.55)}"/><stop offset=".55" stop-color="{color}"/>'
            f'<stop offset="1" stop-color="{shade(color, 0.62)}"/></radialGradient>')


def side_grad(gid: str, color: str) -> str:
    return (f'<linearGradient id="{gid}" x1="0" x2="1" y1="0" y2="0">'
            f'<stop offset="0" stop-color="{shade(color, 1.18)}"/><stop offset=".55" stop-color="{color}"/>'
            f'<stop offset="1" stop-color="{shade(color, 0.7)}"/></linearGradient>')


BASE_DEFS = "".join([
    sphere_grad("sp-coral", CORAL), sphere_grad("sp-navy", NAVY), sphere_grad("sp-peach", PEACH),
    sphere_grad("sp-green", GREEN), sphere_grad("sp-sky", SKY), sphere_grad("sp-paper", "#E9E4DA"),
    side_grad("cy-coral", CORAL), side_grad("cy-navy", NAVY), side_grad("cy-peach", PEACH),
    side_grad("cy-paper", "#E9E4DA"), side_grad("cy-green", GREEN), side_grad("cy-water", WATER),
    side_grad("cy-slate", SLATE),
])

CSS = f"""
text{{font-family:{BODY}}}
.f{{animation:float 6s ease-in-out infinite}}
.f2{{animation:float 7s ease-in-out -2.3s infinite}}
.f3{{animation:float 5.4s ease-in-out -4.1s infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-9px)}}}}
.flow{{stroke-dasharray:5 9;animation:flow 1.1s linear infinite}}
.flowslow{{stroke-dasharray:4 10;animation:flow 2.2s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-28}}}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-in-out infinite}}
.pulse2{{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-in-out -0.8s infinite}}
.pulse3{{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-in-out -1.6s infinite}}
@keyframes pulse{{0%,100%{{opacity:.35;transform:scale(.92)}}50%{{opacity:1;transform:scale(1.06)}}}}
.spin{{transform-box:fill-box;transform-origin:center;animation:spin 5s linear infinite}}
.spinfast{{transform-box:fill-box;transform-origin:center;animation:spin 1.6s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.blink{{animation:blink 1.1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.glow{{animation:glow 3s ease-in-out infinite}}
@keyframes glow{{0%,100%{{opacity:.25}}50%{{opacity:.9}}}}
.bob{{animation:bob 3.2s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-4px)}}}}
.ride{{animation:ride 7s linear infinite}}
@keyframes ride{{0%{{transform:translate(0,0);opacity:0}}8%{{opacity:1}}88%{{opacity:1}}100%{{transform:translate(170px,-98px);opacity:0}}}}
.drive{{animation:drive 6s linear infinite}}
@keyframes drive{{0%{{transform:translate(-40px,-23px);opacity:0}}10%{{opacity:1}}85%{{opacity:1}}100%{{transform:translate(80px,46px);opacity:0}}}}
.walk{{animation:walk 9s ease-in-out infinite}}
@keyframes walk{{0%,100%{{transform:translate(0,0)}}30%{{transform:translate(52px,-30px)}}60%{{transform:translate(100px,4px)}}80%{{transform:translate(40px,18px)}}}}
.press{{animation:press 4.8s ease-in-out infinite}}
@keyframes press{{0%,8%,100%{{transform:translateY(0)}}4%{{transform:translateY(3px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""


def svg_doc(width: int, height: int, body: str, *, title: str, extra_defs: str = "", extra_css: str = "",
            bg: str | None = CREAM, radius: int = 22) -> str:
    bg_rect = (f'<rect width="{width}" height="{height}" rx="{radius}" fill="{bg}"/>' if bg else "")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="{escape(title, {chr(34): "&quot;"})}">'
        f"<title>{escape(title)}</title>"
        f"<defs>{BASE_DEFS}{extra_defs}</defs>"
        f"<style>{CSS}{extra_css}</style>"
        f"{bg_rect}{body}</svg>"
    )


# ---------------------------------------------------------------- text
_NARROW = set("iljI.,'|!:;`")
_SEMI = set("frt()[]{}-/\\ \"*")
_WIDE = set("mwMW@%")


def text_width(s: str, size: float, ls: float = 0.0, bold: bool = False) -> float:
    w = 0.0
    for ch in s:
        if ch in _NARROW:
            f = 0.27
        elif ch in _SEMI:
            f = 0.34
        elif ch in _WIDE:
            f = 0.86
        elif ch.isupper() or ch in "&#+=<>~?":
            f = 0.68
        elif ch.isdigit():
            f = 0.57
        elif ord(ch) > 0x2000:
            f = 0.9
        else:
            f = 0.54
        w += f * size + ls
    return w * (1.06 if bold else 1.0)


def wrap(s: str, width: float, size: float, ls: float = 0.0, bold: bool = False) -> list[str]:
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = f"{cur} {wd}".strip()
        if text_width(trial, size, ls, bold) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def text(x, y, s, *, size=15, fill=NAVY, weight=400, ls=0.0, family=BODY, anchor="start", cls="",
         opacity=None, style="") -> str:
    c = f' class="{cls}"' if cls else ""
    op = f' opacity="{opacity}"' if opacity is not None else ""
    # inline style, because the stylesheet's text{font-family} rule would beat a presentation attribute
    css = (f"font-family:{family};" if family != BODY else "") + style
    keep = "  " in s   # runs of spaces line up terminal columns, so keep them
    if keep:
        css += "white-space:pre;"
    st = f' style="{css}"' if css else ""
    sp = ' xml:space="preserve"' if keep else ""
    return (f'<text{c}{sp} x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'letter-spacing="{ls}" text-anchor="{anchor}"{op}{st}>{escape(s)}</text>')


def para(x, y, s, width, *, size=15, lh=22, fill=NAVY, ls=0.2, weight=400, max_lines=None) -> tuple[str, float]:
    lines = wrap(s, width, size, ls, weight >= 600)
    if max_lines and len(lines) > max_lines:
        raise ValueError(f"Paragraph needs {len(lines)} lines (max {max_lines}): {s[:60]}...")
    out = "".join(text(x, y + i * lh, ln, size=size, fill=fill, ls=ls, weight=weight) for i, ln in enumerate(lines))
    return out, len(lines) * lh


def chip(x, y, label, *, fill=PAPER, stroke=NAVY, color=NAVY, size=12, h=26) -> tuple[str, float]:
    w = text_width(label, size, 0.6) + 22
    svg = (f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{fmt(w)}" height="{h}" rx="{h / 2}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
           + text(x + w / 2, y + h / 2 + size * 0.36, label, size=size, fill=color, weight=600, ls=0.6, anchor="middle"))
    return svg, w


def chips(x, y, labels, max_w, *, gap=8, **kw) -> tuple[str, float]:
    out, cx, cy = [], x, y
    for lb in labels:
        s, w = chip(0, 0, lb, **kw)
        if cx + w > x + max_w and cx > x:
            cx, cy = x, cy + 34
        out.append(chip(cx, cy, lb, **kw)[0])
        cx += w + gap
    return "".join(out), cy - y + 26


def tag(x, y, label, *, dark=True, size=11.5, anchor="middle") -> str:
    """Screen-aligned label pill used to annotate illustrations."""
    w = text_width(label, size, 0.8) + 18
    h = 22
    x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
    bg, fg = (NAVY, PAPER) if dark else (PAPER, NAVY)
    stroke = "" if dark else f' stroke="{NAVY}" stroke-width="1"'
    return (f'<g><rect x="{fmt(x0)}" y="{fmt(y - h / 2)}" width="{fmt(w)}" height="{h}" rx="11" fill="{bg}"{stroke}/>'
            + text(x0 + w / 2, y + size * 0.36, label, size=size, fill=fg, weight=600, ls=0.8, anchor="middle") + "</g>")


# ---------------------------------------------------------------- animated terminal
def terminal(x, y, w, h, title, lines, *, period=14.0, uid="t", size=12.5, lh=20, label=None, label_color=PEACH) -> str:
    """A dark window whose lines type out one after another, hold, then restart.

    lines: list of (text, colour) tuples; text starting with '$ ' is shown as a command.
    """
    out = [f'<g><rect x="{fmt(x)}" y="{fmt(y)}" width="{w}" height="{h}" rx="12" fill="{INK}"/>',
           f'<rect x="{fmt(x)}" y="{fmt(y)}" width="{w}" height="28" rx="12" fill="{NAVY}"/>',
           f'<rect x="{fmt(x)}" y="{fmt(y + 16)}" width="{w}" height="12" fill="{NAVY}"/>']
    for i, c in enumerate((CORAL, PEACH, "#9AA0C3")):
        out.append(f'<circle cx="{fmt(x + 18 + i * 16)}" cy="{fmt(y + 14)}" r="4.5" fill="{c}"/>')
    out.append(text(x + w / 2, y + 18.5, title, size=11, fill="#C9CCE3", ls=1.2, anchor="middle", family=MONO))
    if label:
        out.append(text(x + w - 14, y + 18.5, label, size=10.5, fill=label_color, weight=700, ls=1.6, anchor="end"))
    t = 0.5
    n = len(lines)
    clip_defs = []
    for i, (s, col) in enumerate(lines):
        ty = y + 28 + 22 + i * lh
        tw = mono_width(s, size, 0.2) * 1.04 + 18
        dur_type = min(1.1, max(0.35, len(s) * 0.022))
        k0, k1 = t / period, (t + dur_type) / period
        t += dur_type + (0.55 if s.startswith("$") else 0.25)
        cid = f"{uid}c{i}"
        clip_defs.append(
            f'<clipPath id="{cid}"><rect x="{fmt(x + 12)}" y="{fmt(ty - size - 2)}" height="{size + 8}" width="{fmt(tw)}">'
            f'<animate attributeName="width" dur="{period}s" repeatCount="indefinite" '
            f'values="0;0;{fmt(tw)};{fmt(tw)};0" keyTimes="0;{k0:.4f};{k1:.4f};0.96;1"/></rect></clipPath>')
        color = col
        weight = 700 if s.startswith("$") else 400
        out.append(f'<g clip-path="url(#{cid})">' + text(x + 16, ty, s, size=size, fill=color, family=MONO,
                                                          weight=weight, ls=0.2) + "</g>")
    if t > period * 0.9:
        raise ValueError(f"terminal '{title}' needs a longer period ({t:.1f}s)")
    cy = y + 28 + 22 + n * lh
    if cy + 6 < y + h - 8:
        k = t / period
        out.append(f'<g opacity="0"><animate attributeName="opacity" dur="{period}s" repeatCount="indefinite" '
                   f'values="0;0;1;1;0" keyTimes="0;{k:.4f};{k + 0.002:.4f};0.96;1"/>'
                   + text(x + 16, cy, "$", size=size, fill="#FFFFFF", family=MONO, weight=700)
                   + f'<rect x="{fmt(x + 16 + mono_width("$ ", size, 0.2))}" y="{fmt(cy - size + 1)}" width="{fmt(size * 0.6)}" '
                     f'height="{size + 2}" fill="{PEACH}" class="blink"/></g>')
    out.append("</g>")
    return f'<defs>{"".join(clip_defs)}</defs>' + "".join(out)
