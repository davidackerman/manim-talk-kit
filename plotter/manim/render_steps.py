"""Render a Manim scene as the stepped files the deck plays: one short video per press.

    python render_steps.py <file.py> <SceneName> <output folder> [--draft]

Each ``self.next_section(...)`` in the scene becomes one step. Written to the output folder:

    step_00.png          the first frame: what the slide holds before the first press
    step_NN.mp4          the video played on press NN
    step_NN.png          its last frame: what the slide holds after it

Final quality is 1920x1080 at 30 frames a second; ``--draft`` is 1280x720 at 15, about four
times quicker. Needs only manim (which brings PyAV and Pillow); no ffmpeg on the path.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile

import av


def frame_png(video: str, out: str, last: bool) -> None:
    """Save the first or the last frame of ``video`` as a PNG."""
    with av.open(video) as c:
        image = None
        for f in c.decode(video=0):
            image = f.to_image()
            if not last:
                break
    if image is None:
        raise SystemExit(f"no frames in {video}")
    image.save(out)


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--draft"]
    if len(args) != 3:
        raise SystemExit(__doc__)
    source, scene, out = args
    draft = "--draft" in sys.argv
    size, fps = ("1280,720", "15") if draft else ("1920,1080", "30")
    media = tempfile.mkdtemp(prefix="render_steps_")
    subprocess.run(
        [sys.executable, "-m", "manim", "render", "--resolution", size, "--fps", fps, "--save_sections",
         "--disable_caching", "--media_dir", media, source, scene],
        check=True,
        cwd=os.path.dirname(os.path.abspath(source)) or ".",
    )
    index = None
    for root, _, files in os.walk(media):
        if os.path.basename(root) == "sections" and f"{scene}.json" in files:
            index = os.path.join(root, f"{scene}.json")
    if index is None:
        raise SystemExit("manim wrote no sections: does the scene call self.next_section()?")
    with open(index) as f:
        sections = json.load(f)
    os.makedirs(out, exist_ok=True)
    for n, section in enumerate(sections, 1):
        video = os.path.join(os.path.dirname(index), section["video"])
        step = os.path.join(out, f"step_{n:02d}")
        shutil.copyfile(video, step + ".mp4")
        frame_png(video, step + ".png", last=True)
        if n == 1:
            frame_png(video, os.path.join(out, "step_00.png"), last=False)
        print(f"step {n}: {section.get('name', '')}  {float(section.get('duration', 0)):.1f} s")
    shutil.rmtree(media, ignore_errors=True)
    print(f"{len(sections)} steps in {out}")


if __name__ == "__main__":
    main()
