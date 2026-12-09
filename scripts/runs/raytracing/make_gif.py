"""Turn the rendered frames into the looping GIF shown in the README."""
import sys
from pathlib import Path

from PIL import Image

frames_dir, out = Path(sys.argv[1]), Path(sys.argv[2])
INK = (26, 30, 64, 255)
frames = []
for p in sorted(frames_dir.glob("frame_*.png")):
    im = Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, INK)
    bg.alpha_composite(im)  # pixels no ray hits stay empty, so they show the background
    frames.append(bg.convert("RGB").resize((360, 360), Image.LANCZOS))
frames[0].save(out, save_all=True, append_images=frames[1:], duration=70, loop=0, optimize=True)
print(f"{len(frames)} frames -> {out}")
