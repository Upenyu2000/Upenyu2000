"""Frame real project outputs (images saved in each repo, plus the live ray-tracer render) for the README.

Usage:  PROJECTS_DIR=/path/to/clones python outputs.py
PROJECTS_DIR must hold clones of the project repositories (folder names as below, any case).
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageSequence

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "outputs"
PROJECTS = Path(os.environ.get("PROJECTS_DIR", ROOT.parent))
RAY_GIF = Path(os.environ.get("RAY_GIF", ROOT / "scripts" / "runs" / "raytracing" / "raytracing-live.gif"))

CREAM, NAVY, INK, LINE, PEACH, CORAL = "#F7F5F1", "#2F355C", "#1A1E40", "#E6E0D6", "#F6BD8F", "#E7472B"
FONT_DIRS = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/dejavu"]


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    for d in FONT_DIRS:
        p = Path(d) / name
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.truetype("DejaVuSans.ttf", size)


def repo(name: str) -> Path:
    for p in PROJECTS.iterdir():
        if p.name.lower() == name.lower():
            return p
    raise FileNotFoundError(f"{name} not found in {PROJECTS}")


def flatten(path: Path) -> Image.Image:
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    bg.alpha_composite(im)
    return bg.convert("RGB")


def frame(panels: list[Image.Image], title: str, label: str, *, width=1200, panel_h=420, gap=28, scale=1) -> Image.Image:
    """Place panels side by side (same height) inside a window on a cream card."""
    s = scale
    resized = [p.resize((round(p.width * panel_h * s / p.height), panel_h * s), Image.LANCZOS) for p in panels]
    inner_w = sum(p.width for p in resized) + gap * s * (len(resized) - 1)
    W = width * s
    if inner_w > W - 96 * s:
        k = (W - 96 * s) / inner_w
        resized = [p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS) for p in resized]
        inner_w = sum(p.width for p in resized) + gap * s * (len(resized) - 1)
    ph = max(p.height for p in resized)
    bar = 44 * s
    H = 24 * s + bar + 30 * s + ph + 30 * s + 24 * s
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, W - 1, H - 1), radius=22 * s, fill=CREAM)
    x0, y0, x1, y1 = 24 * s, 24 * s, W - 24 * s, H - 24 * s
    d.rounded_rectangle((x0, y0, x1, y1), radius=14 * s, fill="#FFFFFF", outline=LINE, width=2 * s)
    d.rounded_rectangle((x0, y0, x1, y0 + bar), radius=14 * s, fill=NAVY)
    d.rectangle((x0, y0 + bar - 14 * s, x1, y0 + bar), fill=NAVY)
    for i, c in enumerate((CORAL, PEACH, "#9AA0C3")):
        cx, cy = x0 + 24 * s + i * 20 * s, y0 + bar // 2
        d.ellipse((cx - 6 * s, cy - 6 * s, cx + 6 * s, cy + 6 * s), fill=c)
    f_title, f_label = font("Inter-SemiBold.otf", 15 * s), font("Inter-Bold.otf", 13 * s)
    tw = d.textlength(title, font=f_title)
    d.text(((x0 + x1) / 2 - tw / 2, y0 + bar / 2), title, font=f_title, fill="#C9CCE3", anchor="lm")
    lw = d.textlength(label, font=f_label) + len(label) * 1.6 * s
    lx = x1 - 22 * s - lw
    for ch in label:  # letter-spaced label
        d.text((lx, y0 + bar / 2), ch, font=f_label, fill=PEACH, anchor="lm")
        lx += d.textlength(ch, font=f_label) + 1.6 * s
    x = (W - inner_w) // 2
    y = y0 + bar + 30 * s
    for p in resized:
        card.paste(p, (x, y + (ph - p.height) // 2))
        x += p.width + gap * s
    return card


def credit_risk():
    r = repo("Credit-Risk-Modeling-Monte-Carlo") / "images"
    roc, shap = flatten(r / "ROC Curve.png"), flatten(r / "Feature importance.png")
    frame([roc, shap], "Credit-Risk-Modeling-Monte-Carlo · images/", "FROM THE REPO", panel_h=470).save(
        OUT / "credit-risk-results.png", optimize=True)


def skeleton():
    r = repo("HumanSkeletonAnalysis") / "images"
    loss = flatten(r / "Exercises_loss.png").crop((0, 20, 600, 400))
    joints = flatten(r / "body_part.png").crop((180, 540, 822, 788))
    frame([loss, joints], "HumanSkeletonAnalysis · images/", "FROM THE REPO", panel_h=300).save(
        OUT / "skeleton-results.png", optimize=True)


def cycleiq():
    pdf = repo("cycleiq-revenue-analytics-powerbi-mysql") / "dashboard" / "CycleIQ_bi.pdf"
    tmp = OUT / "_dash"
    os.system(f'pdftoppm -r 160 -f 1 -l 1 -png "{pdf}" "{tmp}"')
    page = next(OUT.glob("_dash*.png"))
    im = Image.open(page).convert("RGB")
    a = np.asarray(im.convert("L"))
    ys, xs = np.where(a < 245)
    im = im.crop((xs.min() - 6, ys.min() - 6, xs.max() + 6, ys.max() + 6))
    page.unlink()
    frame([im], "cycleiq-revenue-analytics-powerbi-mysql · dashboard/CycleIQ_bi.pdf", "FROM THE REPO",
          panel_h=640).save(OUT / "cycleiq-dashboard.png", optimize=True)


def raytracer_gif():
    src = Image.open(RAY_GIF)
    frames, durations = [], []
    for fr in ImageSequence.Iterator(src):
        im = fr.convert("RGB")
        W, bar, pad = im.width + 40, 36, 20
        card = Image.new("RGB", (W, im.height + bar + pad * 2), CREAM)
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((pad - 6, pad - 6, W - pad + 6, card.height - pad + 6), radius=12, fill=NAVY)
        for i, c in enumerate((CORAL, PEACH, "#9AA0C3")):
            cx, cy = pad + 12 + i * 16, pad + bar // 2 - 4
            d.ellipse((cx - 4.5, cy - 4.5, cx + 4.5, cy + 4.5), fill=c)
        f = font("Inter-Bold.otf", 11)
        d.text((W - pad - 4, pad + bar // 2 - 4), "LIVE RUN", font=f, fill="#7CD992", anchor="rm")
        card.paste(im, (pad, pad + bar - 6))
        frames.append(card)
        durations.append(fr.info.get("duration", 80))
    # one shared palette keeps colours steady between frames and the file small
    strip = Image.new("RGB", (frames[0].width, frames[0].height * 4))
    for i, f in enumerate(frames[:: max(1, len(frames) // 4)][:4]):
        strip.paste(f, (0, i * f.height))
    pal = strip.quantize(colors=128, method=Image.Quantize.MEDIANCUT)
    frames = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    frames[0].save(OUT / "raytracing-live.gif", save_all=True, append_images=frames[1:], loop=0,
                   duration=durations, optimize=True, disposal=1)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    credit_risk()
    skeleton()
    cycleiq()
    raytracer_gif()
    for p in sorted(OUT.iterdir()):
        print(f"{p.name:28s} {p.stat().st_size / 1024:7.0f} KB  {Image.open(p).size}")
