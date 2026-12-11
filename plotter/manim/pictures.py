"""Image data for a clip: made-up tissue to try a figure with, the two-colour picture, and the
same data drawn as outlines. Real data goes through the same last two.

    from pictures import *
"""

from __future__ import annotations

import numpy as np
from scipy.ndimage import binary_dilation, binary_erosion, gaussian_filter, label, map_coordinates, zoom

from plot_look import FIXED, MOVING


def nuclei(extent, count: int, radius=(6.0, 12.0), seed: int = 0) -> dict:
    """Where made-up nuclei are, how big and how bright, and a scatter of small spots: a list that
    ``render`` can draw at any scale, so a close view has real detail in it."""
    rng = np.random.default_rng(seed)
    n = len(extent)
    return dict(centre=rng.uniform(0, extent, (count, n)), size=rng.uniform(*radius, (count, 1)) * rng.uniform(0.7, 1.3, (count, n)),
                bright=rng.uniform(0.45, 1.0, count), spot=rng.uniform(0, np.array(extent) - 1, (count * 2, n)), glint=rng.uniform(0.4, 0.9, count * 2), seed=seed)


def render(cells: dict, shape, origin=0.0, scale: float = 1.0) -> np.ndarray:
    """The nuclei drawn into an array of ``shape``, 2-D or 3-D, in [0, 1]: the part of them that
    starts at ``origin``, at ``scale`` pixels for each unit. Ovals with a crisp edge and a
    brighter rim, some grain, small bright spots."""
    shape = tuple(shape)
    out = np.zeros(shape, np.float32)
    for c, r, b in zip((cells["centre"] - origin) * scale, cells["size"] * scale, cells["bright"]):
        lo = np.maximum(np.floor(c - 1.4 * r - 2).astype(int), 0)  # the soft edge reaches past the radius
        hi = np.minimum(np.ceil(c + 1.4 * r + 3).astype(int), shape)
        if (hi <= lo).any():
            continue
        grids = np.ogrid[tuple(slice(a, b_) for a, b_ in zip(lo, hi))]
        d = np.sqrt(sum(((g - ck) / rk) ** 2 for g, ck, rk in zip(grids, c, r)))
        part = tuple(slice(a, b_) for a, b_ in zip(lo, hi))
        out[part] = np.maximum(out[part], b * (0.65 + 0.35 * np.clip(d, 0, 1) ** 2) / (1 + np.exp((d - 1) / 0.07)))
    rng = np.random.default_rng(cells["seed"] + 1)
    noise = rng.normal(size=shape).astype(np.float32)
    grain = gaussian_filter(noise, 1.2)
    grain = grain / grain.std()
    if scale > 1:  # the grain seen from further off is still there, larger
        wide = gaussian_filter(noise, 1.2 * scale)
        grain = 0.8 * grain + 0.6 * wide / wide.std()
    out *= 1 + 0.18 * grain
    spots = np.zeros(shape, np.float32)
    for c, g in zip(((cells["spot"] - origin) * scale).astype(int), cells["glint"]):
        if (c >= 0).all() and (c < shape).all():
            spots[tuple(c)] = g
    out += gaussian_filter(spots, scale) * 12 * scale ** len(shape)
    return np.clip(out, 0, 1)


def tissue(shape, count: int, radius=(6.0, 12.0), seed: int = 0) -> np.ndarray:
    """A made-up image of nuclei, 2-D or 3-D, in [0, 1]. Stands in for a fluorescence image."""
    return render(nuclei(shape, count, radius, seed), shape)


def field(shape, amount: float = 4.0, seed: int = 1) -> np.ndarray:
    """A smooth made-up displacement field of up to ``amount`` pixels: one array per axis."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in shape:
        f = gaussian_filter(rng.normal(size=shape).astype(np.float32), min(shape) / 5)
        out.append(amount * f / np.abs(f).max())
    return np.array(out)


def warped(a: np.ndarray, by: np.ndarray, part: float = 1.0) -> np.ndarray:
    """``a`` read through a displacement field (backward mapping: the value at x comes from
    x + field(x)), or through ``part`` of it, for showing a deformation being applied."""
    grid = np.meshgrid(*[np.arange(n, dtype=np.float32) for n in a.shape], indexing="ij")
    return map_coordinates(a, [g + part * f for g, f in zip(grid, by)], order=1, mode="nearest")


def moved(a: np.ndarray, amount: float = 4.0, seed: int = 1) -> np.ndarray:
    """``a`` pushed through a smooth made-up deformation of up to ``amount`` pixels: a second image
    of the same thing that does not line up with the first."""
    return warped(a, field(a.shape, amount, seed))


def unit(a: np.ndarray, low: float = 1.0, high: float = 99.8) -> np.ndarray:
    """Real data scaled to [0, 1] between two percentiles, which is what a viewer's contrast
    setting does."""
    lo, hi = np.percentile(a, [low, high])
    return np.clip((a.astype(np.float32) - lo) / max(hi - lo, 1e-6), 0, 1)


def outlines(a: np.ndarray, k: int = 3, levels=(0.3, 0.6), blur: float = 1.5, thick: int = 1, least: int = 12) -> np.ndarray:
    """A 2-D image in [0, 1] drawn as a plotter would: a line where it crosses each level, at
    ``k`` times its size, small specks left out. Returns 1 on the lines and 0 elsewhere."""
    big = gaussian_filter(zoom(a.astype(float), k, order=1), blur * k)
    out = np.zeros(big.shape, bool)
    for level in levels:
        inside = big > level
        parts, n = label(inside)
        if n:
            inside &= np.bincount(parts.ravel())[parts] >= least * k * k
        edge = inside & ~binary_erosion(inside)
        out |= binary_dilation(edge, iterations=thick) if thick else edge
    return out.astype(float)


def two_colour(a: np.ndarray, b: np.ndarray, drawn: bool = False) -> np.ndarray:
    """Two images of one thing as a picture: ``a`` in magenta, ``b`` in green, white where they
    agree. Both in [0, 1]. ``drawn``: as outlines. This is the only place colour belongs."""
    def rgb(hex_: str) -> np.ndarray:
        return np.array([int(hex_[i : i + 2], 16) for i in (1, 3, 5)], dtype=float)

    if drawn:
        a, b = outlines(a), outlines(b)
    return np.clip(a[..., None] * rgb(FIXED) + b[..., None] * rgb(MOVING), 0, 255).astype(np.uint8)


def coarse(rgb: np.ndarray, by: int) -> np.ndarray:
    """A picture at a lower resolution, shown at its old size: each ``by`` by ``by`` square of
    pixels becomes their mean."""
    h, w = rgb.shape[0] // by * by, rgb.shape[1] // by * by
    small = rgb[:h, :w].reshape(h // by, by, w // by, by, -1).mean((1, 3))
    return np.repeat(np.repeat(small, by, 0), by, 1).astype(np.uint8)


__all__ = ["nuclei", "render", "tissue", "field", "warped", "moved", "unit", "outlines", "two_colour", "coarse"]
