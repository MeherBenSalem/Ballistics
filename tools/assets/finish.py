"""Weapon finish: per-face texture painting for guns and attachments, at 4 texels per model pixel.

voxel.py describes the geometry (and still paints the plainer 2 texel blocks and item icons). This module paints what
players hold. Every texel knows its position on the model, so the paint follows the shape instead of the rectangle:

* contact shadows: texels next to other geometry are darkened (sampled ambient occlusion);
* worn edges: only edges that are really exposed get a bright line; edges flush with a neighbour stay seamless and
  shallow bevels get a softer line;
* faces buried in other geometry are left out of the model;
* materials: brushed steel, parkerised receivers, moulded polymer, chequering, stippling, wood figure, M-LOK slots,
  cocking serrations, round pins, engraved markings;
* skins are painted in model space, so a camouflage pattern runs across the whole weapon.

Identical faces (rail teeth, mirrored parts) share texels, which keeps the sheets small.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from PIL import Image

from raster import FACE_NORMALS, face_corners, rotation_matrix
from voxel import FACES, VoxelModel, face_dims

DENSITY = 4

# name: (rgb, painter, group). Group: "metal" and "furniture" are recoloured by skins, None keeps its colour.
FINISHES = {
    "anodized": ((78, 83, 93), "coated", "metal"),
    "steel_dark": ((96, 101, 110), "metal", "metal"),
    "steel": ((138, 144, 153), "metal", "metal"),
    "steel_light": ((186, 191, 198), "metal", "metal"),
    "gunmetal": ((84, 97, 116), "metal", "metal"),
    "chrome": ((190, 195, 202), "metal", "metal"),
    "blued": ((66, 75, 94), "metal", "metal"),
    "rail": ((68, 72, 80), "coated", "metal"),
    "mlok": ((78, 83, 93), "mlok", "metal"),
    "vent": ((86, 90, 98), "vent", "metal"),
    "serrated": ((78, 83, 92), "serrated", "metal"),
    "serrated_steel": ((128, 134, 143), "serrated", "metal"),
    "polymer": ((62, 64, 69), "polymer", "furniture"),
    "polymer_grey": ((112, 115, 121), "polymer", "furniture"),
    "grip": ((58, 60, 65), "grip", "furniture"),
    "stipple": ((56, 58, 63), "stipple", "furniture"),
    "ribs": ((64, 66, 71), "ribs", "furniture"),
    "tan": ((172, 148, 108), "polymer", "furniture"),
    "tan_grip": ((160, 136, 98), "grip", "furniture"),
    "tan_mlok": ((172, 148, 108), "mlok", "furniture"),
    "olive": ((98, 106, 74), "polymer", "furniture"),
    "olive_dark": ((76, 83, 58), "polymer", "furniture"),
    "wood": ((143, 95, 56), "wood", "furniture"),
    "wood_dark": ((108, 68, 39), "wood", "furniture"),
    "wood_check": ((122, 80, 47), "grip", "furniture"),
    "bakelite": ((132, 70, 42), "polymer", "furniture"),
    "rubber": ((44, 45, 49), "stipple", "furniture"),
    "white": ((218, 221, 226), "polymer", None),
    "white_vent": ((206, 210, 216), "vent", None),
    "void": ((42, 32, 58), "metal", None),
    "void_plate": ((66, 52, 92), "coated", None),
    "brass": ((214, 174, 84), "brass", None),
    "copper": ((172, 116, 80), "brass", None),
    "accent": ((236, 126, 44), "polymer", None),
    "red": ((200, 52, 46), "polymer", None),
    "shell_red": ((186, 46, 40), "polymer", None),
    "glass": ((56, 112, 136), "glass", None),
    "lens": ((64, 128, 156), "lens", None),
    "lens_glow": ((92, 214, 240), "lens", None),
    "lens_void": ((184, 100, 250), "lens", None),
    "lens_red": ((150, 40, 48), "glass", None),
    "lens_clear": ((150, 200, 220), "clear", None),
    "glow_violet": ((190, 104, 255), "glow", None),
    "glow_cyan": ((104, 230, 255), "glow", None),
    "glow_green": ((120, 255, 140), "glow", None),
    "glow_red": ((255, 66, 54), "glow", None),
    "dot": ((236, 238, 240), "flat", None),
    "recess": ((20, 21, 24), "recess", None),
    "pin": ((120, 126, 135), "pin", None),
    "pin_dark": ((74, 79, 88), "pin", None),
    "pin_brass": ((214, 174, 84), "pin", None),
    "socket": ((82, 87, 96), "socket", None),
}

# Spray-can colours of the skin kits (icons only).
FINISHES.update({
    "kit_desert": ((180, 152, 106), "polymer", None), "kit_arctic": ((214, 218, 222), "polymer", None),
    "kit_crimson": ((158, 38, 42), "polymer", None), "kit_gilded": ((216, 176, 82), "brass", None),
    "kit_void": ((70, 42, 104), "coated", None),
})

SKINS = {
    # skin: (furniture rgb, metal rgb, pattern)
    "desert": ((184, 156, 112), (150, 130, 98), "camo"),
    "arctic": ((216, 220, 225), (168, 175, 183), "digital"),
    "crimson": ((150, 34, 38), (66, 60, 65), "plain"),
    "gilded": ((46, 42, 40), (218, 178, 84), "engraved"),
    "void": ((44, 28, 64), (78, 50, 112), "veins"),
}

# How strongly exposed edges catch the light, per painter.
EDGE = {"metal": 0.30, "coated": 0.27, "polymer": 0.17, "grip": 0.12, "stipple": 0.08, "ribs": 0.14, "mlok": 0.27, "vent": 0.24,
        "serrated": 0.24, "wood": 0.16, "brass": 0.24}
UNSHADED = {"glow", "flat", "clear", "glass", "lens"}
CUTOUT = {"clear", "pin", "socket", "lens"}  # partly see-through, so they cast no contact shadow
EPS = 0.004


# ------------------------------------------------------------------------------------------------------------------
# Geometry queries
# ------------------------------------------------------------------------------------------------------------------

class Solid:
    """Point-in-geometry tests against a list of (rotated) boxes."""

    def __init__(self, boxes):
        self.items = []
        for b in boxes:
            lo, hi = np.array(b.frm, dtype=float), np.array(b.to, dtype=float)
            if ((hi - lo) <= 2 * EPS).any():
                continue
            if b.rot is None:
                self.items.append((lo, hi, None, None, lo, hi))
                continue
            axis, angle, origin = b.rot
            r, o = rotation_matrix(axis, angle), np.array(origin, dtype=float)
            corners = np.array([[(lo, hi)[k >> i & 1][i] for i in range(3)] for k in range(8)])
            world = (corners - o) @ r.T + o
            self.items.append((lo, hi, r, o, world.min(axis=0), world.max(axis=0)))

    def near(self, lo, hi, reach):
        """The boxes whose bounds come within reach of the given bounds."""
        s = Solid([])
        s.items = [i for i in self.items if (i[4] <= hi + reach).all() and (i[5] >= lo - reach).all()]
        return s

    def contains(self, pts):
        out = np.zeros(pts.shape[:-1], dtype=bool)
        for lo, hi, r, o, _, _ in self.items:
            p = pts if r is None else (pts - o) @ r + o
            out |= ((p > lo + EPS) & (p < hi - EPS)).all(axis=-1)
        return out


def _rays():
    """Directions (tangent u, tangent v, normal) and weights over the hemisphere above a face."""
    dirs = [((0.0, 0.0, 1.0), 1.0)]
    for elev, count, weight in ((60, 4, 0.9), (28, 8, 0.62)):
        e = math.radians(elev)
        for k in range(count):
            a = 2 * math.pi * (k + 0.5) / count
            dirs.append(((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)), weight))
    return dirs


RAYS = _rays()
REACH = ((0.22, 1.0), (0.6, 0.72), (1.3, 0.42))


# ------------------------------------------------------------------------------------------------------------------
# Noise (deterministic, evaluated anywhere in model space)
# ------------------------------------------------------------------------------------------------------------------

def _hash(ix, iy, iz, seed):
    h = (ix.astype(np.int64) * 374761393 + iy.astype(np.int64) * 668265263 + iz.astype(np.int64) * 2147483647 + seed * 1274126177) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    h = h ^ (h >> 16)
    return (h & 0xFFFF) / 65535.0


def noise3(p, freq, seed):
    """Smooth value noise in -1..1 at points p (..., 3); freq may differ per axis."""
    q = p * np.array(freq, dtype=float) + 97.0
    i = np.floor(q)
    f = q - i
    f = f * f * (3 - 2 * f)
    i = i.astype(np.int64)
    out = 0.0
    for k in range(8):
        dx, dy, dz = k & 1, k >> 1 & 1, k >> 2 & 1
        w = (f[..., 0] if dx else 1 - f[..., 0]) * (f[..., 1] if dy else 1 - f[..., 1]) * (f[..., 2] if dz else 1 - f[..., 2])
        out = out + w * _hash(i[..., 0] + dx, i[..., 1] + dy, i[..., 2] + dz, seed)
    return out * 2 - 1


# ------------------------------------------------------------------------------------------------------------------
# Engraved markings
# ------------------------------------------------------------------------------------------------------------------

FONT = {
    "0": "111 101 101 101 111", "1": "010 110 010 010 111", "2": "111 001 111 100 111", "3": "111 001 011 001 111",
    "4": "101 101 111 001 001", "5": "111 100 111 001 111", "6": "111 100 111 101 111", "7": "111 001 001 010 010",
    "8": "111 101 111 101 111", "9": "111 101 111 001 111", "A": "010 101 111 101 101", "B": "110 101 110 101 110",
    "C": "011 100 100 100 011", "D": "110 101 101 101 110", "E": "111 100 110 100 111", "F": "111 100 110 100 100",
    "G": "011 100 101 101 011", "H": "101 101 111 101 101", "I": "111 010 010 010 111", "J": "001 001 001 101 010",
    "K": "101 101 110 101 101", "L": "100 100 100 100 111", "M": "10001 11011 10101 10001 10001", "N": "1001 1101 1011 1001 1001",
    "O": "010 101 101 101 010", "P": "110 101 110 100 100", "Q": "010 101 101 110 011", "R": "110 101 110 101 101",
    "S": "011 100 010 001 110", "T": "111 010 010 010 010", "U": "101 101 101 101 111", "V": "101 101 101 101 010",
    "W": "10001 10001 10101 11011 10001", "X": "101 101 010 101 101", "Y": "101 101 010 010 010", "Z": "111 001 010 100 111",
    "-": "000 000 111 000 000", ".": "000 000 000 000 010", " ": "000 000 000 000 000",
}


def text_mask(text):
    """5 texel high letters, one empty column apart."""
    lines = ["0".join(rows) for rows in zip(*(FONT[ch].split() for ch in text))]
    return np.array([[bit == "1" for bit in line] for line in lines])


def _engrave(lum, decal, w, h, bright):
    """Markings: "TEXT" or "TEXT@u,v" with u, v the relative position of its top-left corner."""
    text, _, at = decal.partition("@")
    mask = text_mask(text)
    th, tw = mask.shape
    if tw + 2 > w or th + 2 > h:
        raise ValueError(f"marking {text!r} ({tw}x{th}) does not fit a {w}x{h} face")
    u, v = (float(t) for t in at.split(",")) if at else (0.5, 0.5)
    x, y = int(round((w - tw) * u)), int(round((h - th) * v))
    x, y = min(max(1, x), w - tw - 1), min(max(1, y), h - th - 1)
    # Dark finishes carry pale paint-filled letters, bright steel carries dark engraving.
    lum[y:y + th, x:x + tw][mask] = lum[y:y + th, x:x + tw][mask] * (0.62 if bright else 1.45)


# ------------------------------------------------------------------------------------------------------------------
# Painters: luminance factor per texel
# ------------------------------------------------------------------------------------------------------------------

def _slots(k, m, length, span, slot, gap, height, lum):
    """Rounded slots along k, centred across m. Returns the slot mask; shades the walls."""
    period = slot + gap
    count = max(1, (length - gap) // period)
    if span < height + 2 or length < slot + 2:
        return np.zeros_like(k, dtype=bool)
    start = (length - (count * period - gap)) // 2
    top = (span - height) // 2
    pos = k - start
    phase = np.mod(pos, period)
    inside = (pos >= 0) & (pos < count * period - gap) & (phase < slot) & (m >= top) & (m < top + height)
    if slot > 4:
        inside &= ~(((phase == 0) | (phase == slot - 1)) & ((m == top) | (m == top + height - 1)))
    lum[inside] = 0.20
    lum[inside & (m == top)] = 0.13
    lum[inside & (m == top + height - 1)] = 0.42
    lip = (pos >= 0) & (pos < count * period - gap) & (phase < slot) & (m == top + height)
    lum[lip] *= 1.16
    return inside


def _paint(painter, w, h, pos, face, rng, length_axis_u):
    """Returns (luminance h x w, alpha h x w or None, keep mask of texels that ignore shading)."""
    i, j = np.meshgrid(np.arange(w), np.arange(h))
    k, m = (i, j) if length_axis_u else (j, i)  # along / across the long side
    length, span = (w, h) if length_axis_u else (h, w)
    lum = np.ones((h, w))
    alpha = None
    keep = np.zeros((h, w), dtype=bool)
    grain = rng.uniform(-1, 1, (h, w))
    blotch = noise3(pos, (0.35, 0.35, 0.35), 11)
    side = face in ("north", "south", "east", "west")
    fall = (0.5 - (j + 0.5) / h) if side else 0.0
    if painter in ("metal", "brass"):
        streak = np.repeat(rng.uniform(-1, 1, (1, span)), length, axis=0) if not length_axis_u else np.repeat(rng.uniform(-1, 1, (span, 1)), length, axis=1)
        lum += 0.028 * streak + 0.012 * grain + 0.045 * blotch + 0.13 * fall
        if painter == "brass":
            lum += 0.10 * fall
            lum[np.abs(j - h * 0.3) < 0.6] += 0.16
        if length > 14 and span > 6:
            for _ in range(int(w * h / 420) + (1 if rng.random() < 0.5 else 0)):
                n = int(rng.integers(3, 8))
                a, b = int(rng.integers(1, length - n)), int(rng.integers(1, span - 1))
                lum[(m == b) & (k >= a) & (k < a + n)] += 0.09
    elif painter == "coated":
        lum += 0.022 * grain + 0.05 * blotch + 0.10 * fall
    elif painter == "polymer":
        lum += 0.022 * grain + 0.03 * blotch + 0.09 * fall
    elif painter == "stipple":
        cell = rng.uniform(-1, 1, (h // 2 + 1, w // 2 + 1))
        lum += 0.11 * cell[j // 2, i // 2] + 0.05 * grain + 0.07 * fall
    elif painter == "grip":
        # Diamond chequering.
        a, b = (i + j) % 4, (i - j) % 4
        lum += 0.12
        lum[(a == 0) | (b == 0)] -= 0.24
        lum += 0.015 * grain + 0.07 * fall
    elif painter == "ribs":
        r = m % 4
        lum += 0.05 + 0.015 * grain
        lum[r == 0] += 0.13
        lum[r == 3] -= 0.26
    elif painter == "serrated":
        r = i % 4 if side else k % 4
        lum += 0.015 * grain + 0.10 * fall
        lum[r == 0] = 0.36
        lum[r == 1] += 0.20
    elif painter in ("mlok", "vent"):
        lum += 0.022 * grain + 0.05 * blotch + 0.10 * fall
        if painter == "mlok":
            keep = _slots(k, m, length, span, 10, 4, 4, lum)
        else:
            keep = _slots(k, m, length, span, 3, 3, max(3, span - 4), lum)
    elif painter == "wood":
        axis = 2 if (length_axis_u and face != "north" and face != "south") or face in ("up", "down") else 1
        f = [1.5, 1.5, 1.5]
        f[axis] = 0.10
        warp = noise3(pos, (0.3, 0.3, 0.12), 5) * 1.6
        p = pos.copy()
        p[..., 0] += warp
        p[..., 1] += warp
        rings = np.sin((p[..., 0] * 0.9 + p[..., 1] * 1.5) * 2.6 + noise3(p, (0.25, 0.25, 0.08), 7) * 3.0)
        pores = noise3(p, [v * 2.2 for v in f], 9)
        lum += 0.085 * rings + 0.05 * grain * 0.5 + 0.06 * fall
        lum[pores > 0.42] -= 0.13
    elif painter == "glass":
        d = (i / max(1, w - 1) + j / max(1, h - 1)) / 2
        lum = 1.25 - 0.75 * d
        band = np.abs(i / max(1, w) + j / max(1, h) - 0.62) < 0.10
        lum[band] += 0.7
        lum[(i + j) < (w + h) * 0.10] += 0.3
    elif painter == "clear":
        # See-through lens: only a thin tinted rim and a short glint streak are opaque (cutout rendering).
        edge = (i == 0) | (i == w - 1) | (j == 0) | (j == h - 1)
        glint = (j == i + 2) & (i > 0) & (i < max(3, w // 4)) if w >= 12 else np.zeros_like(edge)
        alpha = np.where((edge & (w > 2) & (h > 2)) | glint, 255, 0)
        lum[glint] = 1.3
    elif painter == "glow":
        c = np.abs(m - (span - 1) / 2) / max(1.0, span / 2)
        lum = 1.28 - 0.42 * c + 0.08 * np.sin(k * 0.6)
    elif painter == "recess":
        lum += 0.5 * ((j + 0.5) / h if side else 0.5) - 0.2 + 0.08 * grain
    elif painter == "lens":
        # Round coated lens: dark rim, soft sky gradient and two glints.
        x, y = (i + 0.5) / w * 2 - 1, (j + 0.5) / h * 2 - 1
        r = np.hypot(x, y)
        alpha = np.where(r <= 1.02, 255, 0)
        lum = 0.95 - 0.35 * y - 0.25 * x
        lum[r > 0.80] *= 0.55
        lum[np.hypot(x + 0.36, y + 0.36) < 0.24] = 1.8
        lum[np.hypot(x - 0.32, y - 0.34) < 0.16] = 1.4
    elif painter in ("pin", "socket"):
        x, y = (i + 0.5) / w * 2 - 1, (j + 0.5) / h * 2 - 1
        r = np.hypot(x, y)
        alpha = np.where(r <= 1.04, 255, 0)
        lum += -0.26 * y + 0.12 - 0.10 * r
        lum[r > 0.74] -= 0.20
        if painter == "socket":
            lum[r < 0.55] = 0.24
        elif w >= 4:
            lum[r < 0.42] = 0.45
    return lum, alpha, keep


@dataclass
class Finish:
    """Per-texel data of a painted sheet, kept so skins can repaint it."""
    materials: list
    material: np.ndarray  # index into materials, -1 where empty
    position: np.ndarray  # model-space position
    luminance: np.ndarray
    sheen: np.ndarray  # 0..1 blend toward white (worn edges)


def _texels(v):
    return max(1, int(math.ceil(v * DENSITY - 1e-6)))


def _colour(rgb, lum, sheen):
    c = np.asarray(rgb, dtype=float) * lum[..., None]
    # Shadows lean cool and lights warm, so dark weapons still show their shapes.
    c = c * np.where(lum[..., None] < 1, np.array([0.985, 0.995, 1.02]), 1.0)
    c = c + (np.array([255.0, 252.0, 244.0]) - c) * sheen[..., None]
    return np.clip(np.rint(c), 0, 255).astype(np.uint8)


def _paint_face(model, bi, face, solid, seed):
    """Paints one face. Returns None when the face is completely buried in other geometry."""
    b = model.boxes[bi]
    fw, fh = face_dims(b, face)
    w, h = _texels(fw), _texels(fh)
    corners, n = _world_face(b, face)
    tl, tr, _, bl = corners
    eu, ev = tr - tl, bl - tl
    u, v = eu / np.linalg.norm(eu), ev / np.linalg.norm(ev)
    fu, fv = (np.arange(w) + 0.5) / w, (np.arange(h) + 0.5) / h
    pos = tl + eu * fu[None, :, None] + ev * fv[:, None, None]
    near = solid.near(corners.min(axis=0), corners.max(axis=0), 1.5)
    buried = near.contains(pos + n * 0.012)
    if buried.all():
        return None

    rgb, painter, _ = FINISHES[b.mat]
    rng = np.random.default_rng((seed * 1000003 + w * 8191 + h * 131 + FACES.index(face) * 17 + sum(map(ord, b.mat))) & 0xFFFFFFFF)
    lum, alpha, keep = _paint(painter, w, h, pos, face, rng, w >= h)
    sheen = np.zeros((h, w))
    if painter not in UNSHADED:
        # Contact shadows.
        shade, total = np.zeros((h, w)), 0.0
        for (du, dv, dn), weight in RAYS:
            d = u * du + v * dv + n * dn
            blocked = np.zeros((h, w))
            for dist, strength in REACH:
                blocked = np.maximum(blocked, near.contains(pos + n * 0.012 + d * dist) * strength)
            shade += blocked * weight
            total += weight
        shade = shade / total
        lum = lum * (1 - 0.62 * np.clip(shade * 1.25, 0, 1))
        # Bevels: the game lights them like the nearest flat side, so their tilt is painted in.
        if b.rot is not None:
            lum = lum * (1 + 0.10 * n[1] * (1 - abs(n[1])) * 4 * 0.5)
        # Worn edges.
        gain = EDGE.get(painter, 0.0)
        if gain and min(w, h) >= 2:
            wear = 0.72 + 0.45 * noise3(pos, (0.9, 0.9, 0.9), 23)
            for out, line, lit in ((-v, np.s_[0, :], 1.0), (v, np.s_[-1, :], 0.42), (-u, np.s_[:, 0], 0.72), (u, np.s_[:, -1], 0.72)):
                half = (np.linalg.norm(ev) / h if out is v or np.allclose(np.abs(out), np.abs(v)) else np.linalg.norm(eu) / w) / 2
                p = pos[line] + out * (half + 0.12)
                over = near.contains(p + n * 0.12)
                shallow = ~near.contains(p - n * 0.06) & ~over
                sharp = shallow & ~near.contains(p - n * 0.2)
                amount = gain * lit * (0.34 * shallow + 0.66 * sharp) * wear[line]
                sheen[line] = np.maximum(sheen[line], np.clip(amount, 0, 1))
    lum = np.where(keep, np.minimum(lum, 0.45), lum)
    sheen = np.where(keep, 0, sheen)
    lum = np.where(buried, lum * 0.8, lum)
    if b.decal and face in ("east", "west"):
        _engrave(lum, b.decal, w, h, sum(rgb) > 340)
    a = np.full((h, w), 255) if alpha is None else alpha
    rgba = np.concatenate([_colour(rgb, np.clip(lum, 0.06, 1.9), sheen), a[..., None].astype(np.uint8)], axis=-1)
    return rgba, pos, np.clip(lum, 0.06, 1.9), sheen


def _world_face(b, face):
    corners, _ = face_corners(b.frm, b.to, face)
    n = np.array(FACE_NORMALS[face], dtype=float)
    if b.rot is not None:
        axis, angle, origin = b.rot
        r, o = rotation_matrix(axis, angle), np.array(origin, dtype=float)
        corners, n = (corners - o) @ r.T + o, r @ n
    return corners, n


def separate(model: VoxelModel, gap=0.012):
    """Pulls back faces that share a plane with an earlier box, so overlapping faces never flicker in game."""
    settled = []  # (corner minimum, corner maximum, normal, plane offset)
    for b in model.boxes:
        for face in FACES:
            if face in b.hidden or min(face_dims(b, face)) < 0.02:
                continue
            axis, end = {"west": (0, 0), "east": (0, 1), "down": (1, 0), "up": (1, 1), "north": (2, 0), "south": (2, 1)}[face]
            for _ in range(6):
                corners, n = _world_face(b, face)
                lo, hi, at = corners.min(axis=0), corners.max(axis=0), float(corners[0] @ n)
                clash = any(abs(at - d) < gap / 2 and m @ n > 0.9999
                            and ((np.minimum(hi, h) - np.maximum(lo, q) > 0.01) | (np.abs(n) > 0.7)).sum() == 3
                            for q, h, m, d in settled)
                if not clash or b.to[axis] - b.frm[axis] < 3 * gap:
                    break
                side = list(b.to if end else b.frm)
                side[axis] = round(side[axis] - gap if end else side[axis] + gap, 4)
                if end:
                    b.to = tuple(side)
                else:
                    b.frm = tuple(side)
            corners, n = _world_face(b, face)
            settled.append((corners.min(axis=0), corners.max(axis=0), n, float(corners[0] @ n)))


def build_texture(model: VoxelModel, seed: int):
    """Paints every visible face. Returns (image, finish data, uv map {(box_index, face): (x, y, w, h)}).

    Overlapping coplanar faces of the model are pulled apart first (see separate).
    """
    separate(model)
    parts = {}
    for part in model.parts():
        # Parts are shaded by themselves and by the weapon's body, never by parts that move or can be swapped.
        parts[part] = Solid([b for b in model.boxes if b.part in (part, "body") and FINISHES[b.mat][1] not in CUTOUT])
    painted, owners, rects = [], {}, {}
    for bi, b in enumerate(model.boxes):
        for f in FACES:
            if f in b.hidden or min(face_dims(b, f)) <= 0:
                continue
            result = _paint_face(model, bi, f, parts[b.part], seed)
            if result is None:
                continue
            key = (b.mat, result[0].shape, result[0].tobytes())
            if key not in owners:
                owners[key] = len(painted)
                painted.append((result, b.mat))
            rects[(bi, f)] = owners[key]
    sizes = [(p[0][0].shape[1], p[0][0].shape[0]) for p in painted]
    order = sorted(range(len(painted)), key=lambda k: (-sizes[k][1], -sizes[k][0], k))
    widest = max(w for w, _ in sizes)
    best = None
    for width in (32, 64, 128, 192, 256, 384, 512):
        if width < widest:
            continue
        places, height = _shelves(sizes, order, width)
        height = (height + 15) // 16 * 16
        if height <= 2 * width and (best is None or width * height < best[0] * best[1]):
            best = (width, height, places)
    width, height, places = best
    average = np.concatenate([p[0][0][..., :3].reshape(-1, 3) for p in painted]).mean(axis=0)
    sheet = np.zeros((height, width, 4), dtype=np.uint8)
    sheet[..., :3], sheet[..., 3] = np.rint(average).astype(np.uint8), 255  # no holes in distant mip levels
    names = sorted({m for _, m in painted})
    data = Finish(names, np.full((height, width), -1), np.zeros((height, width, 3)), np.ones((height, width)), np.zeros((height, width)))
    for k, ((rgba, pos, lum, sheen), mat) in enumerate(painted):
        x, y = places[k]
        area = np.s_[y:y + rgba.shape[0], x:x + rgba.shape[1]]
        sheet[area], data.position[area], data.luminance[area], data.sheen[area] = rgba, pos, lum, sheen
        data.material[area] = names.index(mat)
    uvs = {key: places[k] + sizes[k] for key, k in rects.items()}
    return Image.fromarray(sheet, "RGBA"), data, uvs


def _shelves(sizes, order, width):
    """First-fit shelf packing; returns ({index: (x, y)}, height)."""
    shelves, places, height = [], {}, 0  # shelf: [y, height, used width]
    for k in order:
        w, h = sizes[k]
        for s in shelves:
            if s[2] + w <= width and h <= s[1]:
                places[k] = (s[2], s[0])
                s[2] += w
                break
        else:
            places[k] = (0, height)
            shelves.append([height, h, w])
            height += h
    return places, height


def skin_texture(img: Image.Image, data: Finish, skin: str, seed: int):
    furniture, metal, pattern = SKINS[skin]
    out = np.asarray(img).copy()
    p = data.position
    if pattern == "digital":
        p = np.floor(p * 2) / 2
    for index, name in enumerate(data.materials):
        rgb, _, group = FINISHES[name]
        if group is None:
            continue
        mask = data.material == index
        if not mask.any():
            continue
        q, lum, sheen = p[mask], data.luminance[mask], data.sheen[mask]
        base = np.array(metal if group == "metal" else furniture, dtype=float)
        # Keep a hint of the part's own brightness so receivers, bolts and rails still read as different pieces.
        lum = lum * (sum(rgb) / (290.0 if group == "metal" else 260.0)) ** (0.30 if group == "metal" else 0.16)
        c = np.repeat(base[None], len(q), axis=0)
        if pattern in ("camo", "digital"):
            large = noise3(q, (0.30, 0.34, 0.20) if pattern == "camo" else (0.42, 0.42, 0.30), seed % 997)
            small = noise3(q, (0.55, 0.6, 0.38), seed % 991 + 3)
            c[large > 0.22] *= 0.72 if pattern == "camo" else 0.80
            c[(small > 0.38) & (large <= 0.22)] *= 1.14 if pattern == "camo" else 0.90
            c[(large < -0.42)] *= np.array([0.80, 0.86, 0.80]) if pattern == "camo" else np.array([0.66, 0.70, 0.76])
        elif pattern == "engraved" and group == "metal":
            line = np.abs(noise3(q, (0.55, 0.7, 0.55), seed % 983)) < 0.055
            c[line] *= 0.62
        elif pattern == "veins":
            ridge = np.abs(noise3(q, (0.42, 0.5, 0.30), seed % 977))
            c[ridge < 0.14] *= 1.25
            vein = ridge < 0.045
            c[vein] = np.array([178.0, 92.0, 250.0])
            lum = np.where(vein, np.maximum(lum, 0.85), lum)
        out[mask, :3] = np.clip(
            np.rint(c * lum[:, None] + (np.array([255.0, 252.0, 244.0]) - c * lum[:, None]) * sheen[:, None]), 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")
