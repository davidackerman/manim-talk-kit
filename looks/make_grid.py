"""Draw the comparison grid: one scene's last frame in every palette (across) and style (down).

    python looks/make_grid.py            writes deck/grid.png
"""

import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "..", "scenes")
PALETTES = ["plotter", "blueprint", "explainer", "chalkboard"]
STYLES = ["plot", "solid", "hand"]
W, H, PAD, HEAD, SIDE = 640, 360, 10, 44, 92


def shot(palette, style, folder):
    env = dict(os.environ, TALK_PALETTE=palette, TALK_STYLE=style)
    media = os.path.join(folder, f"{palette}_{style}")
    subprocess.run([sys.executable, "-m", "manim", "render", "-s", "--resolution", "1280,720", "--disable_caching", "--media_dir", media,
                    "example_schematic.py", "ExampleSchematic"], check=True, cwd=SCENES, env=env, capture_output=True)
    for root, _, files in os.walk(media):
        for f in files:
            if f.endswith(".png"):
                return Image.open(os.path.join(root, f)).convert("RGB").resize((W, H), Image.LANCZOS)
    raise SystemExit(f"no picture for {palette} {style}")


with tempfile.TemporaryDirectory() as folder:
    with ThreadPoolExecutor(6) as pool:
        jobs = {(p, s): pool.submit(shot, p, s, folder) for p in PALETTES for s in STYLES}
    pictures = {k: j.result() for k, j in jobs.items()}

font = ImageFont.truetype(os.path.join(HERE, "..", "deck", "fonts", "IBMPlexMono-Regular.ttf"), 22)
sheet = Image.new("RGB", (SIDE + len(PALETTES) * (W + PAD) + PAD, HEAD + len(STYLES) * (H + PAD) + PAD), "#101010")
draw = ImageDraw.Draw(sheet)
for i, p in enumerate(PALETTES):
    draw.text((SIDE + PAD + i * (W + PAD) + W / 2, HEAD / 2), p, font=font, fill="#e0e0e0", anchor="mm")
for j, s in enumerate(STYLES):
    draw.text((SIDE / 2 + PAD / 2, HEAD + PAD + j * (H + PAD) + H / 2), s, font=font, fill="#e0e0e0", anchor="mm")
    for i, p in enumerate(PALETTES):
        sheet.paste(pictures[(p, s)], (SIDE + PAD + i * (W + PAD), HEAD + PAD + j * (H + PAD)))
sheet.save(os.path.join(HERE, "..", "deck", "grid.png"))
print("wrote deck/grid.png")
