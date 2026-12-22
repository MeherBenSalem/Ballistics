"""Reusable, detail-rich weapon components for the voxel models.

Every function adds boxes to a Gun (see guns.py) and returns useful anchor points. Coordinates are model pixels:
barrel toward -Z, +Y up, weapon centred on x = 8. Sub-pixel sizes are fine (Java models accept floats); finish.py
paints 4 texels per pixel, so 0.25 px details still get their own texels and buried faces cost nothing.

Java item models only allow one rotation per box, about one axis, in 22.5 degree steps. Everything round, bevelled or
raked below is built inside that rule.
"""
from __future__ import annotations

import math

CX = 8.0
GRIP_TILT = -22.5
SQRT2 = math.sqrt(2)


def rot_point(p, axis, angle, origin):
    a = math.radians(angle)
    x, y, z = (p[i] - origin[i] for i in range(3))
    c, s = math.cos(a), math.sin(a)
    if axis == "x":
        y, z = y * c - z * s, y * s + z * c
    elif axis == "y":
        x, z = x * c + z * s, -x * s + z * c
    else:
        x, y = x * c - y * s, x * s + y * c
    return [round(x + origin[0], 3), round(y + origin[1], 3), round(z + origin[2], 3)]


# ------------------------------------------------------------------------------------------------------------------
# Bevelled solids
# ------------------------------------------------------------------------------------------------------------------

def bevel(g, part, name, frm, to, mat, c=0.4, edges="all", axis="z", decal=None):
    """Box with 45 degree bevels of size c along `axis`.

    `edges`: "all", "top", "bottom", or a set of corner names. For axis "z" (barrel) and "y" (upright) corners combine
    t/b (top/bottom; front/back for axis y) with l/r; for axis "x" they combine t/b with f/k (front/back).
    """
    a = "xyz".index(axis)
    # (p, q): the bevelled plane. q is "up" for z and x; for y it is -z (front).
    p, q = {"z": (0, 1), "x": (2, 1), "y": (0, 2)}[axis]
    low, high = {"z": ("l", "r"), "x": ("f", "k"), "y": ("l", "r")}[axis]
    up, down = ("t", "b") if axis != "y" else ("b", "t")  # largest q is top, or the back for axis y
    if edges == "all":
        corners = {t + s for t in "tb" for s in (low, high)}
    elif edges in ("top", "bottom"):
        corners = {edges[0] + s for s in (low, high)}
    else:
        corners = set(edges)
    lo, hi = list(map(float, frm)), list(map(float, to))

    def slab(suffix, p0, p1, q0, q1, mark=None):
        f, t = list(lo), list(hi)
        f[p], t[p], f[q], t[q] = p0, p1, q0, q1
        g.box(part, name + suffix, f, t, mat, decal=mark)

    has_up = {s for s in (low, high) if up + s in corners}
    has_down = {s for s in (low, high) if down + s in corners}
    q0, q1 = lo[q] + (c if has_down else 0), hi[q] - (c if has_up else 0)
    slab("", lo[p], hi[p], q0, q1, decal)
    if has_up:
        slab("_hi", lo[p] + (c if low in has_up else 0), hi[p] - (c if high in has_up else 0), q1, hi[q])
    if has_down:
        slab("_lo", lo[p] + (c if low in has_down else 0), hi[p] - (c if high in has_down else 0), lo[q], q0)
    half, deep = c / SQRT2, c / SQRT2 * 0.96
    for vertical, sides in ((1, has_up), (-1, has_down)):
        for side in sorted(sides):  # a fixed order keeps the generated files reproducible
            sp = 1 if side == high else -1
            mp = (hi[p] if sp > 0 else lo[p]) - sp * c / 2
            mq = (hi[q] if vertical > 0 else lo[q]) - vertical * c / 2
            f, t = list(lo), list(hi)
            f[a], t[a] = lo[a] + 0.01, hi[a] - 0.01
            f[p], t[p] = mp - half, mp + half
            f[q], t[q] = (mq - deep, mq) if vertical > 0 else (mq, mq + deep)
            # Angle that turns the strip's outer face from +-q to the corner's diagonal.
            angle = 45 * sp * vertical * (-1 if axis == "z" else 1)
            origin = [0.0, 0.0, 0.0]
            origin[a], origin[p], origin[q] = (lo[a] + hi[a]) / 2, mp, mq
            g.box(part, f"{name}_bevel_{'t' if vertical > 0 else 'b'}{side}", f, t, mat, rot=(axis, angle, origin))


def segment(g, part, name, y, z, length, angle, thick, width, mat, cx=CX):
    """Bar starting at (y, z), running toward +Z and turned down by `angle` (a multiple of 22.5); y is its top line."""
    g.box(part, name, (cx - width / 2, y - thick, z), (cx + width / 2, y, z + length), mat, rot=("x", angle, (cx, y, z)))


def overlay(g, part, name, x_side, y0, y1, z0, z1, mat, h=0.05, rot=None, decal=None, cx=CX):
    """Thin plate lying on a side face (x_side = the face it sits on)."""
    x0, x1 = (x_side, x_side + h) if x_side > cx else (x_side - h, x_side)
    g.box(part, name, (x0, y0, z0), (x1, y1, z1), mat, rot=rot, decal=decal)


def sides(fn, g, part, name, half, *args, cx=CX, **kwargs):
    """Calls fn for the left and right side faces, `half` pixels from the centre line."""
    fn(g, part, name + "_l", cx - half, *args, **kwargs)
    fn(g, part, name + "_r", cx + half, *args, **kwargs)


def pin(g, part, name, x_side, y, z, size=1.0, mat="pin", h=0.05, rot=None, cx=CX):
    """Round pin or screw head: one painted face with see-through corners."""
    right = x_side > cx
    x0, x1 = (x_side, x_side + h) if right else (x_side - h, x_side)
    g.box(part, name, (x0, y - size / 2, z - size / 2), (x1, y + size / 2, z + size / 2), mat, rot=rot,
          hidden=("north", "south", "up", "down", "west" if right else "east"))


def knob(g, part, name, x0, x1, y, z, r, mat, cap=None):
    """Octagonal button or knob along X."""
    h = r * math.tan(math.radians(22.5))
    mid = ((x0 + x1) / 2, y, z)
    for k, (dy, dz) in enumerate(((h, r), (r, h))):
        e = 0.008 * k
        g.box(part, f"{name}_{k}", (x0 + e, y - dy, z - dz), (x1 - e, y + dy, z + dz), mat)
        g.box(part, f"{name}_{k}x", (x0 + 0.016 + e, y - dy, z - dz), (x1 - 0.016 - e, y + dy, z + dz), mat, rot=("x", 45, mid))
    if cap:
        pin(g, part, name + "_cap", x1 if (x0 + x1) / 2 > CX else x0, y, z, size=r * 1.3, mat=cap)


# ------------------------------------------------------------------------------------------------------------------
# Round stock: barrels, tubes, suppressors
# ------------------------------------------------------------------------------------------------------------------

def tube(g, part, name, cy, r, z0, z1, mat, cx=CX, fine=False):
    """Regular octagon (16-sided with fine=True) along the barrel axis; r is the distance to its flat sides."""
    turns = (0, 45, 22.5, -22.5) if fine else (0, 45)
    h = r * math.tan(math.radians(11.25 if fine else 22.5))
    mid = (cx, cy, (z0 + z1) / 2)
    e = 0.0
    for turn in turns:
        for dx, dy in ((h, r), (r, h)):
            g.box(part, f"{name}_{turn}_{'v' if dx < dy else 'h'}", (cx - dx, cy - dy, z0 + e), (cx + dx, cy + dy, z1 - e), mat,
                  rot=("z", turn, mid) if turn else None)
            e += 0.008


def ring(g, part, name, cy, r, z, length, mat, cx=CX, fine=False):
    tube(g, part, name, cy, r, z, z + length, mat, cx, fine)


def crown(g, part, name, cy, r, z, mat="steel_dark", cx=CX, bore=0.5):
    """Barrel crown: a recessed step and the bore."""
    tube(g, part, name, cy, r * 0.86, z - 0.12, z + 0.1, mat, cx)
    tube(g, part, name + "_bore", cy, r * bore, z - 0.16, z, "recess", cx)


def ports(g, part, name, cy, r, z, length, width, where="lrt", mat="recess", cx=CX):
    """Dark openings on the flats of a tube."""
    h, w = 0.02, width / 2
    if "l" in where:
        g.box(part, name + "_l", (cx - r - h, cy - w, z), (cx - r + 0.05, cy + w, z + length), mat)
    if "r" in where:
        g.box(part, name + "_r", (cx + r - 0.05, cy - w, z), (cx + r + h, cy + w, z + length), mat)
    if "t" in where:
        g.box(part, name + "_t", (cx - w, cy + r - 0.05, z), (cx + w, cy + r + h, z + length), mat)
    if "b" in where:
        g.box(part, name + "_b", (cx - w, cy - r - h, z), (cx + w, cy - r + 0.05, z + length), mat)


def lens(g, part, name, cy, r, z, mat="lens", cx=CX, rear=False):
    """Round lens: one painted face with see-through corners, facing the muzzle (or the shooter when rear)."""
    g.box(part, name, (cx - r, cy - r, z - 0.02), (cx + r, cy + r, z + 0.02), mat,
          hidden=("east", "west", "up", "down", "north" if rear else "south"))


# ------------------------------------------------------------------------------------------------------------------
# Rails and mounting surfaces
# ------------------------------------------------------------------------------------------------------------------

def picatinny(g, part, name, y, z0, z1, width=2.0, mat="rail", cx=CX, pitch=1.0, base_h=0.35, tooth_h=0.45):
    """MIL-STD-1913 style rail: undercut base, continuous shoulder and low teeth every `pitch` pixels."""
    top = y + base_h + tooth_h
    g.box(part, name + "_base", (cx - width / 2 + 0.3, y, z0), (cx + width / 2 - 0.3, top - 0.5, z1), mat)
    g.box(part, name + "_shoulder", (cx - width / 2, top - 0.5, z0), (cx + width / 2, top - 0.25, z1), mat)
    count = int((z1 - z0 + pitch * 0.45) / pitch)
    first = z0 + ((z1 - z0) - (count * pitch - pitch * 0.45)) / 2
    for i in range(count):
        z = first + i * pitch
        g.box(part, f"{name}_t{i}", (cx - width / 2 + 0.1, top - 0.25, z), (cx + width / 2 - 0.1, top, z + pitch * 0.55), mat)
    return top


def bottom_rail(g, part, name, y, z0, z1, width=2.0, mat="rail", cx=CX, pitch=1.0):
    """The same rail facing down (accessory rail under a handguard)."""
    low = y - 0.8
    g.box(part, name + "_base", (cx - width / 2 + 0.3, low + 0.5, z0), (cx + width / 2 - 0.3, y, z1), mat)
    g.box(part, name + "_shoulder", (cx - width / 2, low + 0.25, z0), (cx + width / 2, low + 0.5, z1), mat)
    count = int((z1 - z0 + pitch * 0.45) / pitch)
    first = z0 + ((z1 - z0) - (count * pitch - pitch * 0.45)) / 2
    for i in range(count):
        z = first + i * pitch
        g.box(part, f"{name}_t{i}", (cx - width / 2 + 0.1, low, z), (cx + width / 2 - 0.1, low + 0.25, z + pitch * 0.55), mat)
    return low


def sling_loop(g, part, name, x_side, y, z, mat="socket"):
    """Quick-detach sling socket: a round boss with a dark hole."""
    out = 0.16 if x_side > CX else -0.16
    x0, x1 = sorted((x_side, x_side + out))
    knob(g, part, name, x0, x1, y, z, 0.5, "steel_dark")
    pin(g, part, name + "_hole", x_side + out, y, z, size=0.86, mat=mat, h=0.02)


# ------------------------------------------------------------------------------------------------------------------
# Fire control
# ------------------------------------------------------------------------------------------------------------------

def trigger_guard(g, part, front_z, back_z, bottom_y, top_y, mat="polymer", width=1.4, thick=0.55, cx=CX):
    """Slim bow with a bevelled front corner and a rear corner that sweeps up into the grip."""
    w, t = min(width, 1.1), min(thick, 0.4)
    c = min(1.0, (top_y - bottom_y) * 0.45)
    hw = w / 2
    g.box(part, "guard_front", (cx - hw, bottom_y + c, front_z), (cx + hw, top_y, front_z + t), mat)
    g.box(part, "guard_bottom", (cx - hw, bottom_y, front_z + c), (cx + hw, bottom_y + t, back_z), mat)
    # Corner: the outer face runs from (bottom, front + c) to (bottom + c, front).
    mid = (cx, bottom_y + c / 2, front_z + c / 2)
    half = c / SQRT2 + 0.06
    g.box(part, "guard_corner", (cx - hw + 0.01, mid[1], mid[2] - half), (cx + hw - 0.01, mid[1] + t, mid[2] + half), mat, rot=("x", 45, mid))


def trigger(g, part, z, top_y, bottom_y, mat="steel", blade=False, cx=CX):
    """Curved trigger: three short pieces, hooking forward at the tip."""
    span = top_y - bottom_y
    y1, y2 = top_y - span * 0.36, top_y - span * 0.72
    g.box(part, "trigger", (cx - 0.28, y1, z), (cx + 0.28, top_y, z + 0.5), mat)
    g.box(part, "trigger_curve", (cx - 0.28, y2 - 0.05, z + 0.02), (cx + 0.28, y1 + 0.12, z + 0.48), mat, rot=("x", -22.5, (cx, y1, z + 0.25)))
    tip = rot_point((cx, y2, z + 0.25), "x", -22.5, (cx, y1, z + 0.25))
    g.box(part, "trigger_tip", (cx - 0.28, tip[1] - span * 0.3, tip[2] - 0.2), (cx + 0.28, tip[1] + 0.1, tip[2] + 0.2), mat, rot=("x", 22.5, (cx, tip[1], tip[2])))
    if blade:
        g.box(part, "trigger_safety", (cx - 0.1, bottom_y + 0.5, z - 0.1), (cx + 0.1, top_y - 0.5, z + 0.05), "steel_light")


def pistol_grip(g, part, z, top_y, length=3.0, depth=7.5, width=2.4, mat="grip", cx=CX, finger_grooves=True,
                cap_mat=None, tilt=GRIP_TILT, core="polymer", medallion=None):
    """Raked pistol grip: rounded core, textured side panels, soft finger swells, palm swell and a flared cap.

    Returns the hand anchor (grip centre).
    """
    origin = (cx, top_y, z + length / 2)
    hw = width / 2
    rot = ("x", tilt, origin)
    low = top_y - depth
    g.box(part, "grip", (cx - hw + 0.5, low, z), (cx + hw - 0.5, top_y, z + length), core, rot=rot)
    g.box(part, "grip_round", (cx - hw + 0.2, low, z + 0.24), (cx + hw - 0.2, top_y, z + length - 0.24), core, rot=rot)
    g.box(part, "grip_panel", (cx - hw, low + 0.55, z + 0.55), (cx + hw, top_y - depth * 0.14, z + length - 0.5), mat, rot=rot)
    g.box(part, "grip_swell", (cx - hw + 0.35, top_y - depth * 0.62, z + length - 0.1), (cx + hw - 0.35, top_y - depth * 0.12, z + length + 0.22), core, rot=rot)
    if finger_grooves:
        for i in range(3):
            y = top_y - depth * (0.22 + 0.24 * i)
            g.box(part, f"grip_finger_{i}", (cx - hw + 0.42, y - depth * 0.17, z - 0.14), (cx + hw - 0.42, y, z + 0.1), core, rot=rot)
    g.box(part, "grip_cap", (cx - hw + 0.02, low - 0.3, z - 0.08), (cx + hw - 0.02, low + 0.12, z + length + 0.1), cap_mat or core, rot=rot)
    g.box(part, "grip_cap_foot", (cx - hw + 0.3, low - 0.48, z + 0.25), (cx + hw - 0.3, low - 0.3, z + length - 0.2), cap_mat or core, rot=rot)
    if medallion:
        for side in (-1, 1):
            pin(g, part, f"grip_medallion_{'l' if side < 0 else 'r'}", cx + side * hw, top_y - depth * 0.42, z + length * 0.52, size=0.9, mat=medallion, rot=rot)
    c = [cx, top_y - depth * 0.5, z + length / 2]
    return rot_point(c, "x", tilt, origin)


def selector(g, part, x_side, y, z, mat="steel"):
    """Fire selector: round hub, swept lever and safe / fire marks."""
    s = 1 if x_side > CX else -1
    tag = "r" if s > 0 else "l"
    x0, x1 = sorted((x_side, x_side + 0.2 * s))
    knob(g, part, "selector_hub_" + tag, x0, x1, y, z, 0.42, mat, cap="pin_dark")
    x0, x1 = sorted((x_side + 0.04 * s, x_side + 0.3 * s))
    g.box(part, "selector_lever_" + tag, (x0, y - 0.16, z + 0.2), (x1, y + 0.18, z + 1.35), mat, rot=("x", 22.5, (CX, y, z)))
    overlay(g, part, "selector_safe_" + tag, x_side, y + 0.55, y + 0.8, z + 0.75, z + 1.0, "dot", h=0.02)
    overlay(g, part, "selector_fire_" + tag, x_side, y - 1.15, y - 0.9, z + 0.75, z + 1.0, "red", h=0.02)


# ------------------------------------------------------------------------------------------------------------------
# Sights
# ------------------------------------------------------------------------------------------------------------------

def folding_front_sight(g, part, rail_top, z, cx=CX, mat="steel_dark"):
    """Flip-up front sight with protective wings and a centre post. Returns the post tip height."""
    bevel(g, part, "fs_clamp", (cx - 1.08, rail_top - 0.54, z - 0.82), (cx + 1.08, rail_top + 0.3, z + 0.82), mat, c=0.2, edges="top")
    knob(g, part, "fs_nut", cx + 1.08, cx + 1.3, rail_top - 0.1, z, 0.3, "steel", cap="pin")
    g.box(part, "fs_body", (cx - 0.7, rail_top + 0.3, z - 0.4), (cx + 0.7, rail_top + 0.85, z + 0.4), mat)
    for s, tag in ((-1, "l"), (1, "r")):
        x0, x1 = sorted((cx + 0.62 * s, cx + 0.92 * s))
        g.box(part, "fs_wing_" + tag, (x0, rail_top + 0.6, z - 0.34), (x1, rail_top + 2.0, z + 0.34), mat)
        g.box(part, "fs_wing_tip_" + tag, (x0, rail_top + 2.0, z - 0.2), (x1, rail_top + 2.35, z + 0.2), mat)
    tip = rail_top + 1.95
    g.box(part, "fs_post", (cx - 0.13, rail_top + 0.85, z - 0.13), (cx + 0.13, tip, z + 0.13), "steel_light")
    return tip


def aperture_rear_sight(g, part, rail_top, z, center_y, cx=CX, mat="steel_dark"):
    """Flip-up rear aperture: clamp, ears and a round-cornered ring whose centre sits at center_y."""
    bevel(g, part, "rs_clamp", (cx - 1.08, rail_top - 0.54, z - 0.82), (cx + 1.08, rail_top + 0.3, z + 0.82), mat, c=0.2, edges="top")
    for s, tag in ((-1, "l"), (1, "r")):
        x0, x1 = sorted((cx + 0.7 * s, cx + 0.98 * s))
        g.box(part, "rs_ear_" + tag, (x0, rail_top + 0.3, z - 0.32), (x1, center_y + 0.35, z + 0.32), mat)
        g.box(part, "rs_ear_tip_" + tag, (x0, center_y + 0.35, z - 0.18), (x1, center_y + 0.65, z + 0.18), mat)
    knob(g, part, "rs_drum", cx + 0.98, cx + 1.28, rail_top + 0.85, z, 0.34, "steel", cap="pin")
    r, t, d = 0.38, 0.24, 0.13
    g.box(part, "rs_ring_top", (cx - r, center_y + r, z - d), (cx + r, center_y + r + t, z + d), mat)
    g.box(part, "rs_ring_bottom", (cx - r, center_y - r - t, z - d), (cx + r, center_y - r, z + d), mat)
    g.box(part, "rs_ring_l", (cx - r - t, center_y - r - 0.08, z - d), (cx - r, center_y + r + 0.08, z + d), mat)
    g.box(part, "rs_ring_r", (cx + r, center_y - r - 0.08, z - d), (cx + r + t, center_y + r + 0.08, z + d), mat)
    g.box(part, "rs_stem", (cx - 0.7, rail_top + 0.3, z - d), (cx + 0.7, center_y - r - t + 0.02, z + d), mat)


def notch_rear_sight(g, part, top_y, z, height=1.0, cx=CX, mat="steel_dark", dots=True, length=1.0):
    g.box(part, "rear_base", (cx - 1.0, top_y - 0.1, z - 0.3), (cx + 1.0, top_y + 0.3, z + length), mat)
    for s, tag in ((-1, "l"), (1, "r")):
        x0, x1 = sorted((cx + 0.35 * s, cx + 1.0 * s))
        g.box(part, "rear_ear_" + tag, (x0, top_y + 0.3, z + 0.25), (x1, top_y + height, z + length), mat)
        g.box(part, "rear_slope_" + tag, (x0, top_y + 0.3, z - 0.1), (x1, top_y + height * 0.62, z + 0.25), mat)
        if dots:
            mid = cx + 0.68 * s
            g.box(part, "rear_dot_" + tag, (mid - 0.14, top_y + height - 0.55, z + length), (mid + 0.14, top_y + height - 0.27, z + length + 0.03), "dot")
    return top_y + height - 0.4


def post_front_sight(g, part, top_y, z, height=0.8, cx=CX, mat="steel_dark", dot=True):
    g.box(part, "front_post", (cx - 0.3, top_y - 0.1, z + 0.25), (cx + 0.3, top_y + height, z + 0.9), mat)
    g.box(part, "front_ramp", (cx - 0.3, top_y - 0.1, z - 0.15), (cx + 0.3, top_y + height * 0.5, z + 0.25), mat)
    if dot:
        g.box(part, "front_dot", (cx - 0.15, top_y + height - 0.45, z + 0.9), (cx + 0.15, top_y + height - 0.15, z + 0.93), "dot")
    return top_y + height


# ------------------------------------------------------------------------------------------------------------------
# Magazines and stocks
# ------------------------------------------------------------------------------------------------------------------

def stick_mag(g, part, top_y, z0, z1, straight, curved=0.0, width=2.0, mat="polymer", base_mat="polymer", cx=CX, curve_angle=22.5,
              ribs=2, window=None):
    """Box magazine with rounded spines, raised side ribs and a flared floorplate; optionally curving forward."""
    hw = width / 2
    zc, bottom = (z0 + z1) / 2, top_y - straight
    turn = ("x", curve_angle, (cx, bottom, zc)) if curved > 0 else None

    def shell(tag, y0, y1, rot):
        g.box(part, "mag_core" + tag, (cx - hw + 0.32, y0, z0), (cx + hw - 0.32, y1, z1), mat, rot=rot)
        g.box(part, "mag_body" + tag, (cx - hw, y0, z0 + 0.28), (cx + hw, y1, z1 - 0.28), mat, rot=rot)
        for i in range(ribs):
            z = z0 + (z1 - z0) * (i + 1) / (ribs + 1)
            g.box(part, f"mag_rib{tag}_{i}", (cx - hw - 0.1, y0 + 0.1, z - 0.18), (cx + hw + 0.1, y1 - (0.0 if tag else 0.5), z + 0.18), mat, rot=rot)

    shell("", bottom, top_y, None)
    if curved > 0:
        # The curved half starts a little higher so its rounded shoulder fills the joint.
        shell("_curve", bottom - curved, bottom + 0.45, turn)
        bottom -= curved
    if window:
        for s, tag in ((-1, "l"), (1, "r")):
            for i in range(3):
                overlay(g, part, f"mag_window_{tag}_{i}", cx + s * hw, bottom + 0.7 + i * 0.9, bottom + 1.2 + i * 0.9, zc - 0.3, zc + 0.3, window, h=0.04, rot=turn)
    g.box(part, "mag_base", (cx - hw - 0.15, bottom - 0.5, z0 - 0.15), (cx + hw + 0.15, bottom + 0.1, z1 + 0.2), base_mat, rot=turn)
    g.box(part, "mag_base_lip", (cx - hw + 0.1, bottom - 0.7, z0 + 0.3), (cx + hw - 0.1, bottom - 0.5, z1 - 0.1), base_mat, rot=turn)


def butt_pad(g, part, z, y0, y1, width=3.0, cx=CX, mat="rubber"):
    """Rubber recoil pad with rounded ends and a grooved face."""
    hw = width / 2
    bevel(g, part, "butt_pad", (cx - hw, y0, z), (cx + hw, y1, z + 0.8), mat, c=0.45, edges={"tk", "bk"}, axis="x")
    count = max(3, int((y1 - y0) / 1.1))
    for i in range(count):
        y = y0 + 0.8 + (y1 - y0 - 1.6) * i / (count - 1)
        g.box(part, f"butt_rib_{i}", (cx - hw + 0.25, y - 0.18, z + 0.8), (cx + hw - 0.25, y + 0.18, z + 0.95), mat)
