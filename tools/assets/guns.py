"""Weapon geometry and presentation data. One function per weapon builds its voxel model and visuals.

Coordinates are Java model pixels: barrel toward -Z (north), +Y up, weapon centred on x = 8.
Parts: body (static), action (slide/bolt/pump/cylinder/charging handle), magazine, stock, sights and muzzle
(the built-in muzzle device, hidden when a muzzle attachment is fitted).
`visuals` mirrors the gun_visuals JSON read by GunVisuals.java. Attachments, aiming, muzzle flash and the animations all
hang on those anchors, so geometry can be reworked freely as long as the anchors stay where they are.
"""
from __future__ import annotations

from kit import (CX, GRIP_TILT, aperture_rear_sight, bevel, bottom_rail, butt_pad, crown, folding_front_sight, knob, lens,
                 notch_rear_sight, overlay, picatinny, pin, pistol_grip, ports, post_front_sight, ring, rot_point, segment, selector,
                 sides, sling_loop, stick_mag, trigger, trigger_guard, tube)
from voxel import VoxelModel


class Gun:
    def __init__(self, name, animations, scale=0.55):
        self.model = VoxelModel(name)
        self.name = name
        self.visuals = {"animations": "remnants_ballistics:" + animations, "scale": scale}

    def box(self, part, name, frm, to, mat, rot=None, hidden=(), decal=None):
        self.model.box(part, name, frm, to, mat, rot, hidden, decal)
        return self

    def set(self, **kwargs):
        self.visuals.update(kwargs)
        return self


PISTOL_SPRINT = {"position": [0.0, -0.12, 0.08], "rotation": [-28, 20, 12]}
RIFLE_SPRINT = {"position": [0.04, -0.1, 0.06], "rotation": [-18, 42, 14]}


def long_gun(g, pivot, sight, muzzle, left_hand, mounts, pivots, hip=None, ads=0.26, shell="casing", flash=1.0, hip_rot=None,
             eject=None):
    g.set(pivot=pivot, hip=hip or [0.30, -0.35, -0.54], hip_rotation=hip_rot or [2, -7, 0], ads_distance=ads, sight=sight,
          muzzle=muzzle, eject=eject or [9.8, 9.4, 9], left_hand=left_hand, mounts=mounts, pivots=pivots, sprint=RIFLE_SPRINT,
          shell=shell, flash_size=flash)


# ==================================================================================================================
# R-9 Sidearm: striker-fired polymer service pistol
# ==================================================================================================================

def r9_sidearm():
    g = Gun("r9_sidearm", "pistol", scale=0.6)
    # Slide (action): bevelled top and nose, cocking serrations front and rear, a lightening window over the barrel.
    bevel(g, "action", "slide", (6.65, 8.75, 0.6), (9.35, 11.6, 15.0), "anodized", c=0.55, edges="top")
    bevel(g, "action", "slide_nose", (6.8, 8.9, 0.0), (9.2, 11.35, 0.6), "anodized", c=0.55, edges="top")
    sides(overlay, g, "action", "serr_rear", 1.35, 8.95, 11.0, 11.7, 14.6, "serrated")
    sides(overlay, g, "action", "serr_front", 1.35, 8.95, 11.0, 1.1, 2.9, "serrated")
    sides(overlay, g, "action", "window", 1.35, 9.85, 10.95, 3.4, 4.7, "recess", h=0.02)
    sides(overlay, g, "action", "window_barrel", 1.35, 10.05, 10.75, 3.5, 4.6, "copper", h=0.035)
    overlay(g, "action", "marking", 6.65, 9.2, 10.9, 5.4, 11.2, "anodized", h=0.02, decal="R-9@0.1,0.5")
    g.box("action", "port", (8.3, 10.15, 4.95), (9.4, 11.63, 8.65), "recess")
    g.box("action", "barrel_hood", (7.55, 10.3, 5.1), (9.43, 11.66, 8.5), "copper")
    g.box("action", "extractor", (9.35, 10.35, 8.75), (9.5, 10.75, 10.9), "steel")
    bevel(g, "action", "striker_plate", (6.95, 8.95, 15.0), (9.05, 11.3, 15.2), "steel_dark", c=0.4, edges="top")
    g.box("action", "striker_dot", (7.75, 9.75, 15.2), (8.25, 10.25, 15.26), "accent")
    # Barrel muzzle and guide rod below it.
    tube(g, "body", "barrel_muzzle", 10.1, 0.62, -0.35, 1.2, "copper")
    crown(g, "body", "barrel_crown", 10.1, 0.62, -0.35, "copper")
    tube(g, "body", "guide_rod", 8.95, 0.3, -0.12, 0.6, "steel_dark")
    # Frame (polymer): bevelled dust cover with an accessory rail, controls, undercut guard.
    bevel(g, "body", "dust_cover", (6.75, 7.1, 0.7), (9.25, 8.75, 9.2), "polymer", c=0.4, edges="bottom")
    bottom_rail(g, "body", "acc_rail", 7.1, 1.3, 5.0, width=1.9, mat="polymer")
    bevel(g, "body", "frame", (6.75, 6.3, 8.8), (9.25, 8.75, 15.1), "polymer", c=0.35, edges="bottom")
    g.box("body", "frame_tail", (6.95, 7.5, 15.1), (9.05, 8.7, 15.9), "polymer")
    trigger_guard(g, "body", 5.2, 10.8, 4.1, 7.2, "polymer", width=1.1, thick=0.4)
    g.box("body", "guard_grip", (7.5, 5.3, 5.08), (8.5, 6.6, 5.25), "stipple")
    trigger(g, "body", 8.5, 7.0, 4.8, "steel_dark", blade=True)
    overlay(g, "body", "slide_stop", 6.75, 8.2, 8.62, 7.6, 10.2, "steel_dark", h=0.18)
    overlay(g, "body", "slide_stop_tab", 6.75, 8.05, 8.72, 9.4, 10.24, "serrated", h=0.26)
    sides(overlay, g, "body", "takedown", 1.25, 7.75, 8.2, 6.2, 7.1, "steel_dark", h=0.15)
    sides(pin, g, "body", "pin_front", 1.25, 7.5, 8.4, size=0.75, mat="pin_dark")
    sides(pin, g, "body", "pin_rear", 1.25, 7.55, 13.6, size=0.75, mat="pin_dark")
    knob(g, "body", "mag_release", 9.25, 9.45, 6.9, 10.7, 0.38, "steel_dark")
    pivot = pistol_grip(g, "body", 10.2, 6.6, length=4.4, depth=7.6, width=2.5, mat="stipple", finger_grooves=True)
    segment(g, "body", "beavertail", 7.75, 14.2, 2.3, -22.5, 0.7, 1.7, "polymer")
    # Magazine (follows the grip angle).
    g_origin = (8, 6.6, 12.4)
    rot = ("x", GRIP_TILT, g_origin)
    g.box("magazine", "mag", (7.25, -1.4, 10.6), (8.75, 6.4, 14.1), "steel", rot=rot)
    g.box("magazine", "mag_base", (6.9, -2.2, 10.2), (9.1, -1.45, 14.7), "polymer", rot=rot)
    g.box("magazine", "mag_base_pad", (7.15, -2.5, 10.5), (8.85, -2.2, 14.4), "stipple", rot=rot)
    g.box("magazine", "mag_base_tab", (7.3, -2.35, 14.7), (8.7, -1.6, 14.95), "accent", rot=rot)
    # Sights: three-dot.
    sight_y = notch_rear_sight(g, "sights", 11.6, 13.4, height=1.0)
    post_front_sight(g, "sights", 11.6, 0.9, height=0.65)
    g.set(pivot=pivot, hip=[0.27, -0.29, -0.56], hip_rotation=[0, -4, 0], ads_distance=0.46,
          sight=[8, sight_y, 14], muzzle=[8, 10.0, -0.55], eject=[9.6, 10.9, 6.8], left_hand=[7.4, 1.4, 12.0],
          mounts={"optic": [8, 11.6, 9.5], "muzzle": [8, 10.0, -0.55], "magazine": [8, 1.5, 12.2]},
          pivots={"action": [8, 10, 8], "magazine": [8, 1.5, 12.2]},
          sprint=PISTOL_SPRINT, shell="casing", flash_size=0.8)
    return g


# ==================================================================================================================
# ARX-16: modern direct-impingement carbine with free-float M-LOK handguard
# ==================================================================================================================

def arx_16():
    g = Gun("arx_16", "rifle", scale=0.5)
    # Upper receiver
    bevel(g, "body", "upper", (6.55, 8.2, 3.6), (9.45, 11.0, 14.4), "anodized", c=0.5, edges="top")
    rail_top = picatinny(g, "body", "upper_rail", 11.0, 3.7, 14.3)
    overlay(g, "body", "port_frame", 9.45, 8.55, 10.25, 6.7, 10.9, "anodized", h=0.12)
    overlay(g, "body", "port_recess", 9.57, 8.75, 10.05, 6.95, 10.65, "recess", h=0.015)
    g.box("body", "dust_cover", (9.5, 7.55, 6.95), (9.66, 8.6, 10.65), "steel_dark", rot=("z", 22.5, (9.5, 8.6, 8.8)))
    g.box("body", "brass_deflector", (9.45, 9.1, 10.9), (9.85, 10.4, 11.3), "anodized")
    g.box("body", "brass_deflector_face", (9.55, 9.2, 10.75), (10.05, 10.2, 11.15), "anodized", rot=("y", 45, (9.75, 9.7, 11.0)))
    tube(g, "body", "forward_assist", 9.65, 0.42, 11.4, 13.0, "anodized", cx=9.6)
    tube(g, "body", "forward_assist_btn", 9.65, 0.32, 13.0, 13.35, "serrated", cx=9.6)
    overlay(g, "action", "bolt_carrier", 9.57, 8.85, 9.95, 7.6, 10.0, "steel_light", h=0.03)
    overlay(g, "action", "bolt_key", 9.6, 9.3, 9.5, 7.8, 9.6, "recess", h=0.015)
    g.box("action", "ch_shaft", (7.3, 10.5, 14.4), (8.7, 10.95, 15.3), "anodized")
    bevel(g, "action", "ch_tee", (6.5, 10.42, 15.0), (9.5, 11.05, 15.65), "anodized", c=0.25, edges={"bl", "br"}, axis="y")
    g.box("action", "ch_latch", (6.15, 10.52, 14.95), (6.6, 10.95, 15.5), "serrated_steel")
    # Free-float handguard: bevelled tube with M-LOK slots on the flats, top rail and a short bottom rail.
    bevel(g, "body", "handguard", (6.35, 7.15, -9.0), (9.65, 11.0, 3.3), "anodized", c=0.95)
    sides(overlay, g, "body", "hg_slots", 1.65, 8.12, 10.03, -8.7, 3.0, "mlok", h=0.03)
    g.box("body", "hg_slots_bottom", (7.32, 7.11, -2.6), (8.68, 7.2, 3.0), "mlok")
    bevel(g, "body", "hg_cap", (6.45, 7.25, -9.3), (9.55, 10.9, -8.98), "steel_dark", c=0.92)
    picatinny(g, "body", "hg_rail", 11.0, -8.9, 3.5)
    bottom_rail(g, "body", "hg_bottom_rail", 7.1, -7.6, -3.0)
    bevel(g, "body", "barrel_nut", (6.5, 7.35, 3.2), (9.5, 10.95, 3.75), "steel_dark", c=0.9)
    sling_loop(g, "body", "qd_front", 9.65, 9.05, -7.6)
    # Barrel and built-in flash hider (muzzle part).
    tube(g, "body", "barrel", 9.4, 0.6, -14.4, -9.3, "steel_dark")
    tube(g, "body", "barrel_shoulder", 9.4, 0.78, -10.6, -9.3, "steel_dark")
    tube(g, "body", "thread_collar", 9.4, 0.68, -14.35, -13.9, "steel")
    tube(g, "muzzle", "flash_hider", 9.4, 0.82, -15.55, -14.3, "steel_dark")
    tube(g, "muzzle", "fh_collar", 9.4, 0.9, -14.6, -14.26, "steel")
    ports(g, "muzzle", "fh_slot", 9.4, 0.82, -15.4, 0.75, 0.42)
    crown(g, "muzzle", "fh_crown", 9.4, 0.76, -15.6)
    # Lower receiver: bevelled magwell, fire controls, engraved markings.
    bevel(g, "body", "lower", (6.7, 5.7, 4.0), (9.3, 8.2, 13.6), "anodized", c=0.35, edges="bottom")
    overlay(g, "body", "marking", 6.7, 6.2, 8.1, 4.4, 8.8, "anodized", h=0.02, decal="ARX@0.6,0.4")
    overlay(g, "body", "marking_r", 9.3, 6.2, 8.1, 4.2, 8.4, "anodized", h=0.02, decal="5.56@0.0,0.4")
    bevel(g, "body", "magwell", (6.7, 4.1, 4.5), (9.3, 5.75, 8.7), "anodized", c=0.4, edges={"tl", "tr"}, axis="y")
    bevel(g, "body", "magwell_flare", (6.5, 3.65, 4.3), (9.5, 4.2, 8.9), "anodized", c=0.4, edges={"tl", "tr"}, axis="y")
    trigger_guard(g, "body", 8.8, 12.4, 3.9, 5.8, "anodized", width=1.1, thick=0.36)
    trigger(g, "body", 10.1, 5.8, 4.3, "steel")
    overlay(g, "body", "mag_fence", 9.3, 6.0, 6.35, 8.2, 10.0, "anodized", h=0.22)
    knob(g, "body", "mag_release", 9.3, 9.6, 6.75, 9.0, 0.36, "steel", cap="pin_dark")
    overlay(g, "body", "bolt_catch", 6.7, 6.9, 8.1, 9.0, 9.7, "steel_dark", h=0.22)
    overlay(g, "body", "bolt_catch_pad", 6.7, 7.5, 8.1, 9.7, 10.4, "serrated", h=0.26)
    selector(g, "body", 6.7, 7.2, 12.0)
    selector(g, "body", 9.3, 7.2, 12.0)
    sides(pin, g, "body", "pivot_pin", 1.3, 7.75, 4.6, size=0.75)
    sides(pin, g, "body", "takedown_pin", 1.3, 7.75, 13.1, size=0.75)
    sides(pin, g, "body", "hammer_pin", 1.3, 6.8, 11.0, size=0.75, mat="pin_dark")
    pivot = pistol_grip(g, "body", 11.6, 5.7, length=3.0, depth=7.4, width=2.3, mat="grip")
    # Magazine: ribbed polymer with witness windows and a coloured floorplate edge.
    stick_mag(g, "magazine", 4.2, 4.9, 8.3, straight=5.0, curved=4.4, window="brass")
    # Stock: buffer tube with castle nut; open-frame stock with a cheek tube and an adjustment lever.
    ring(g, "stock", "castle_nut", 9.4, 1.02, 14.4, 0.55, "serrated")
    tube(g, "stock", "buffer_tube", 9.4, 0.8, 14.9, 25.6, "anodized")
    for i in range(3):
        g.box("stock", f"tube_stop_{i}", (7.75, 8.52, 15.6 + i * 1.0), (8.25, 8.62, 16.1 + i * 1.0), "recess")
    bevel(g, "stock", "stock_cheek", (6.75, 8.3, 18.6), (9.25, 11.1, 25.8), "polymer", c=0.6, edges="top")
    bevel(g, "stock", "stock_heel", (6.75, 4.9, 24.0), (9.25, 8.5, 26.4), "polymer", c=0.4, edges={"tl", "tr"}, axis="y")
    g.box("stock", "stock_heel_top", (6.95, 8.4, 25.7), (9.05, 11.2, 26.4), "polymer")
    segment(g, "stock", "stock_strut", 8.45, 18.9, 6.4, 22.5, 0.95, 1.9, "polymer")
    segment(g, "stock", "stock_lever", 7.55, 19.0, 3.0, 22.5, 0.5, 0.9, "polymer_grey")
    sides(overlay, g, "stock", "stock_panel", 1.25, 8.7, 10.1, 19.4, 23.6, "stipple", h=0.03)
    sling_loop(g, "stock", "qd_rear", 9.25, 9.5, 24.8)
    butt_pad(g, "stock", 26.4, 4.8, 11.3, width=2.7)
    # Folding iron sights.
    rear_center = 13.25
    aperture_rear_sight(g, "sights", rail_top, 12.6, rear_center)
    folding_front_sight(g, "sights", rail_top, -7.4)
    long_gun(g, pivot, sight=[8, rear_center, 12.6], muzzle=[8, 9.4, -15.9], left_hand=[8, 6.4, -4.0],
             mounts={"optic": [8, rail_top, 9.5], "muzzle": [8, 9.4, -14.3], "underbarrel": [8, 6.3, -4.5],
                     "stock": [8, 9.4, 14.4], "magazine": [8, 4.2, 6.6]},
             pivots={"action": [8, 10.8, 15.0], "magazine": [8, 4.2, 6.6]}, eject=[9.7, 9.4, 8.8])
    return g


# ==================================================================================================================
# Ironfang .50: gas-operated magnum hand cannon
# ==================================================================================================================

def ironfang_50():
    g = Gun("ironfang_50", "pistol", scale=0.56)
    # Slide (action): brushed steel saddle that rides below the fixed barrel.
    bevel(g, "action", "slide", (6.45, 8.5, 0.6), (9.55, 11.45, 15.6), "steel", c=0.35, edges="top")
    sides(overlay, g, "action", "slide_flute", 1.55, 9.0, 9.35, 1.0, 5.4, "recess", h=0.015)
    sides(overlay, g, "action", "serr", 1.55, 8.75, 10.9, 11.7, 13.3, "serrated_steel")
    sides(overlay, g, "action", "safety", 1.55, 9.7, 10.25, 13.6, 15.2, "steel_dark", h=0.24)
    sides(overlay, g, "action", "safety_dot", 1.55, 9.2, 9.45, 14.9, 15.15, "red", h=0.02)
    overlay(g, "action", "marking", 6.45, 9.4, 11.2, 0.9, 11.6, "steel", h=0.02, decal="IRONFANG@0.5,0.4")
    overlay(g, "action", "port_frame", 9.55, 9.45, 10.95, 5.9, 10.0, "recess", h=0.02)
    overlay(g, "action", "port_case", 9.57, 9.85, 10.55, 6.9, 8.6, "brass", h=0.05)
    overlay(g, "action", "port_tip", 9.57, 9.98, 10.42, 6.2, 6.9, "copper", h=0.05)
    # Fixed barrel: heavy bevelled block with top rail, bored face and gas port.
    bevel(g, "body", "barrel_block", (6.75, 8.4, -2.4), (9.25, 12.6, 0.55), "steel_dark", c=0.6)
    bevel(g, "body", "barrel_top", (6.9, 11.3, 0.55), (9.1, 12.6, 15.2), "steel_dark", c=0.5, edges="top")
    sides(overlay, g, "body", "barrel_cut", 1.25, 9.4, 11.6, -1.8, -1.3, "recess", h=0.015)
    sides(overlay, g, "body", "barrel_cut_b", 1.25, 9.4, 11.6, -0.9, -0.4, "recess", h=0.015)
    picatinny(g, "body", "top_rail", 12.6, -1.6, 13.4, width=1.6, mat="rail")
    crown(g, "body", "muzzle_face", 10.6, 1.05, -2.4, "steel", bore=0.62)
    tube(g, "body", "gas_port", 9.05, 0.26, -2.46, -2.3, "recess")
    # Frame and grip with wood panels.
    bevel(g, "body", "frame", (6.6, 6.0, 0.4), (9.4, 8.5, 15.2), "steel_dark", c=0.45, edges="bottom")
    bevel(g, "body", "frame_nose", (6.75, 6.7, -0.6), (9.25, 8.45, 0.4), "steel_dark", c=0.45, edges="bottom")
    trigger_guard(g, "body", 4.4, 11.0, 3.5, 6.1, "steel_dark", width=1.1, thick=0.4)
    g.box("body", "guard_hook", (7.5, 4.6, 4.1), (8.5, 6.0, 4.42), "serrated")
    trigger(g, "body", 8.2, 6.0, 4.2, "brass")
    overlay(g, "body", "slide_stop", 6.6, 7.85, 8.4, 7.4, 10.6, "steel", h=0.2)
    overlay(g, "body", "takedown", 6.6, 7.5, 8.2, 3.2, 4.0, "steel", h=0.2)
    sides(pin, g, "body", "frame_pin", 1.4, 7.0, 8.2, size=0.75)
    sides(pin, g, "body", "frame_pin_rear", 1.4, 7.2, 13.7, size=0.75)
    g_origin = (8, 6.6, 12.6)
    rot = ("x", GRIP_TILT, g_origin)
    g.box("body", "grip_frame", (7.05, -2.2, 10.4), (8.95, 6.6, 14.8), "steel_dark", rot=rot)
    for tag, x0, x1 in (("l", 6.75, 7.05), ("r", 8.95, 9.25)):
        g.box("body", "grip_wood_" + tag, (x0, -1.7, 10.6), (x1, 6.2, 14.6), "wood_dark", rot=rot)
    for tag, x0, x1 in (("l", 6.55, 6.75), ("r", 9.25, 9.45)):
        g.box("body", "grip_panel_" + tag, (x0, -1.2, 11.0), (x1, 5.6, 14.2), "wood_check", rot=rot)
    for tag, x in (("l", 6.55), ("r", 9.45)):
        pin(g, "body", "grip_medallion_" + tag, x, 2.4, 12.6, size=1.1, mat="pin_brass", rot=rot)
    bevel(g, "body", "hammer", (7.55, 9.3, 15.6), (8.45, 10.9, 16.3), "steel", c=0.3, edges={"tk"}, axis="x")
    segment(g, "body", "hammer_spur", 10.9, 15.9, 1.0, -22.5, 0.4, 0.8, "serrated_steel")
    segment(g, "body", "beavertail", 7.3, 14.8, 2.2, -22.5, 0.7, 1.7, "steel_dark")
    g.box("magazine", "mag", (7.25, -2.1, 10.7), (8.75, 6.4, 14.5), "steel", rot=rot)
    g.box("magazine", "mag_base", (6.9, -2.9, 10.3), (9.1, -2.2, 15.0), "steel_dark", rot=rot)
    g.box("magazine", "mag_base_pad", (7.15, -3.15, 10.6), (8.85, -2.9, 14.7), "rubber", rot=rot)
    pivot = rot_point([8, 2.2, 12.6], "x", GRIP_TILT, g_origin)
    sight_y = notch_rear_sight(g, "sights", 13.35, 13.6, height=0.9)
    post_front_sight(g, "sights", 13.35, -1.8, height=0.6)
    g.set(pivot=pivot, hip=[0.27, -0.30, -0.58], hip_rotation=[0, -4, 0], ads_distance=0.48,
          sight=[8, sight_y, 14.2], muzzle=[8, 10.6, -2.6], eject=[9.8, 10.2, 7.8], left_hand=[7.3, 1.2, 12.4],
          mounts={"optic": [8, 13.45, 9.5], "muzzle": [8, 10.6, -2.6], "magazine": [8, 1.5, 12.6]},
          pivots={"action": [8, 10, 8], "magazine": [8, 1.5, 12.6]},
          sprint=PISTOL_SPRINT, shell="casing", flash_size=1.25)
    return g


# ==================================================================================================================
# Warden .357: double-action revolver with full underlug
# ==================================================================================================================

def warden_357():
    g = Gun("warden_357", "revolver", scale=0.58)
    tube(g, "body", "barrel", 9.6, 0.86, -6.4, 4.8, "steel", fine=True)
    bevel(g, "body", "underlug", (7.4, 7.3, -6.3), (8.6, 9.2, 3.4), "steel", c=0.3, edges="bottom")
    bevel(g, "body", "underlug_nose", (7.5, 7.7, -6.6), (8.5, 9.0, -6.3), "steel", c=0.3, edges="bottom")
    tube(g, "body", "ejector_rod", 7.85, 0.3, 3.4, 5.0, "steel_light")
    # Ventilated rib: posts with daylight between them under a grooved sighting plane.
    for i, z in enumerate((-6.2, -3.9, -1.6, 0.7, 3.0)):
        g.box("body", f"rib_post_{i}", (7.75, 10.35, z), (8.25, 10.62, z + 1.2), "steel_dark")
    g.box("body", "vent_rib", (7.5, 10.6, -6.4), (8.5, 10.85, 4.8), "serrated")
    segment(g, "body", "front_ramp", 11.15, -6.2, 1.9, -22.5, 0.7, 0.55, "steel_dark")
    g.box("body", "front_blade", (7.74, 10.8, -5.0), (8.26, 11.9, -4.4), "steel_dark")
    g.box("body", "front_insert", (7.72, 11.35, -5.06), (8.28, 11.86, -4.36), "red")
    crown(g, "body", "crown", 9.6, 0.8, -6.4, "steel", bore=0.55)
    overlay(g, "body", "marking", 7.4, 7.4, 9.15, -5.6, 2.6, "steel", h=0.02, decal="WARDEN@0.5,0.4")
    overlay(g, "body", "marking_r", 8.6, 7.4, 9.15, -5.6, 2.6, "steel", h=0.02, decal=".357@0.5,0.4")
    # Frame: recoil shield, top strap, crane side and a removable side plate.
    bevel(g, "body", "frame_rear", (6.85, 5.8, 10.55), (9.15, 10.6, 13.8), "steel", c=0.45, edges={"bl", "br"}, axis="y")
    knob(g, "body", "recoil_shield", 6.6, 9.4, 8.7, 11.3, 1.5, "steel")
    bevel(g, "body", "frame_bottom", (6.9, 5.8, 4.4), (9.1, 6.7, 10.6), "steel", c=0.35, edges="bottom")
    g.box("body", "frame_front", (6.95, 6.3, 4.3), (9.05, 10.7, 4.95), "steel")
    bevel(g, "body", "top_strap", (7.0, 10.6, 4.4), (9.0, 11.3, 12.4), "steel", c=0.35, edges="top")
    g.box("body", "rear_groove", (7.72, 11.24, 5.0), (8.28, 11.33, 10.6), "serrated")
    g.box("body", "rear_notch_l", (7.1, 11.2, 10.8), (7.7, 12.0, 11.6), "steel_dark")
    g.box("body", "rear_notch_r", (8.3, 11.2, 10.8), (8.9, 12.0, 11.6), "steel_dark")
    pin(g, "body", "plate_screw_1", 9.15, 6.8, 11.4, size=0.75)
    pin(g, "body", "plate_screw_2", 9.15, 9.9, 12.9, size=0.75)
    sides(pin, g, "body", "trigger_pin", 1.15, 7.0, 13.0, size=0.75, mat="pin_dark")
    overlay(g, "body", "cylinder_release", 6.6, 8.9, 9.6, 11.6, 13.2, "serrated", h=0.22)
    bevel(g, "body", "hammer", (7.6, 9.6, 13.6), (8.4, 11.0, 14.5), "steel_dark", c=0.35, edges={"tf"}, axis="x")
    segment(g, "body", "hammer_spur", 10.95, 14.1, 1.35, -22.5, 0.4, 0.95, "serrated")
    trigger_guard(g, "body", 6.0, 11.4, 3.3, 5.9, "steel", width=1.1, thick=0.38)
    trigger(g, "body", 8.4, 5.9, 3.8, "steel_dark")
    # Grip: walnut stocks around the frame with chequered panels, brass medallions and a flared toe.
    g_origin = (8, 6.4, 13.4)
    rot = ("x", GRIP_TILT, g_origin)
    g.box("body", "grip_frame", (7.35, -0.2, 11.2), (8.65, 7.6, 15.6), "steel", rot=rot)
    g.box("body", "grip_wood", (6.75, -1.0, 11.35), (9.25, 6.2, 15.35), "wood", rot=rot)
    g.box("body", "grip_wood_round", (6.95, -1.2, 11.0), (9.05, 5.9, 15.65), "wood", rot=rot)
    g.box("body", "grip_toe", (6.65, -1.35, 11.6), (9.35, 0.3, 15.8), "wood", rot=rot)
    g.box("body", "grip_check", (6.68, 0.7, 11.8), (9.32, 3.6, 15.0), "wood_check", rot=rot)
    sides(pin, g, "body", "medallion", 1.25, 4.8, 13.4, size=0.95, mat="pin_brass", rot=rot)
    pivot = rot_point([8, 2.4, 13.4], "x", GRIP_TILT, g_origin)
    # Cylinder (action): round, fluted, with cartridge heads at the rear face.
    tube(g, "action", "cylinder", 8.7, 1.84, 5.0, 10.3, "gunmetal", fine=True)
    for i, (dx, dy) in enumerate(((0, 1), (0, -1), (1, 0), (-1, 0))):
        hx, hy = (0.26, 0.03) if dx == 0 else (0.03, 0.26)
        x, y = 8 + dx * 1.84, 8.7 + dy * 1.84
        g.box("action", f"flute_{i}", (x - hx, y - hy, 5.0), (x + hx, y + hy, 8.4), "recess")
        # Flutes on the diagonals.
        g.box("action", f"flute_diag_{i}", (x - hx, y - hy, 5.0), (x + hx, y + hy, 8.4), "recess", rot=("z", 45, (8, 8.7, 7.0)))
        g.box("action", f"stop_{i}", (x - hx * 0.7, y - hy, 9.0), (x + hx * 0.7, y + hy, 9.5), "recess", rot=("z", 22.5, (8, 8.7, 7.0)))
    for i, (dx, dy) in enumerate(((0, 1.12), (0.97, 0.56), (0.97, -0.56), (0, -1.12), (-0.97, -0.56), (-0.97, 0.56))):
        tube(g, "action", f"case_{i}", 8.7 + dy, 0.4, 10.3, 10.48, "brass", cx=8 + dx)
        g.box("action", f"primer_{i}", (8 + dx - 0.12, 8.7 + dy - 0.12, 10.48), (8 + dx + 0.12, 8.7 + dy + 0.12, 10.5), "steel_light")
    g.box("action", "crane", (7.4, 6.7, 4.96), (8.6, 7.3, 5.3), "steel")
    g.set(pivot=pivot, hip=[0.27, -0.30, -0.58], hip_rotation=[0, -4, 0], ads_distance=0.5,
          sight=[8, 11.7, 11.2], muzzle=[8, 9.6, -6.6], eject=[9.7, 9.5, 8], left_hand=[7.3, 1.4, 13.4],
          mounts={"optic": [8, 11.3, 8.0], "muzzle": [8, 9.6, -6.6]},
          pivots={"action": [8, 7.15, 7.7], "magazine": [8, 8.7, 10.5]},
          sprint=PISTOL_SPRINT, shell="none", flash_size=1.1)
    return g


# ==================================================================================================================
# Viper-9: roller-delayed 9 mm submachine gun
# ==================================================================================================================

def viper_9():
    g = Gun("viper_9", "smg", scale=0.54)
    # Stamped receiver: bevelled top, pressed ribs along the sides.
    bevel(g, "body", "receiver", (6.65, 7.8, -1.5), (9.35, 11.0, 11.6), "anodized", c=0.7, edges="top")
    sides(overlay, g, "body", "receiver_rib", 1.35, 8.05, 8.35, -0.8, 10.8, "anodized", h=0.14)
    rail_top = picatinny(g, "body", "top_rail", 11.0, 1.0, 10.4)
    overlay(g, "body", "marking", 6.65, 8.45, 10.25, 3.0, 9.2, "anodized", h=0.02, decal="VIPER@0.3,0.4")
    # Cocking tube with a folding handle, slim ribbed handguard.
    tube(g, "body", "cocking_tube", 10.1, 0.85, -7.6, -1.5, "anodized", fine=True)
    tube(g, "body", "cocking_cap", 10.1, 0.92, -7.8, -7.2, "steel_dark")
    g.box("action", "cocking_handle", (5.6, 9.85, -6.35), (7.2, 10.35, -5.65), "steel")
    knob(g, "action", "cocking_knob", 5.0, 5.7, 10.1, -6.0, 0.5, "polymer")
    overlay(g, "body", "cocking_slot", 7.15, 9.95, 10.25, -6.6, -2.2, "recess", h=0.02)
    bevel(g, "body", "handguard", (6.65, 7.1, -7.3), (9.35, 9.7, -1.4), "polymer", c=0.7, edges="bottom")
    for i in range(5):
        z = -6.8 + i * 1.05
        sides(overlay, g, "body", f"hg_rib_{i}", 1.35, 7.9, 9.4, z, z + 0.5, "polymer", h=0.12)
    g.box("body", "hand_stop", (7.0, 6.6, -7.3), (9.0, 7.2, -6.7), "polymer")
    tube(g, "body", "barrel", 9.0, 0.55, -9.6, -7.3, "steel")
    # Hooded front sight.
    g.box("body", "hood_base", (7.3, 10.8, -7.7), (8.7, 11.4, -6.9), "steel_dark")
    for tag, x0, x1 in (("l", 7.0, 7.28), ("r", 8.72, 9.0)):
        g.box("body", "hood_post_" + tag, (x0, 11.5, -7.65), (x1, 13.4, -6.95), "steel_dark")
        g.box("body", "hood_corner_" + tag, (x0 + (0.0 if tag == "l" else -0.42), 13.4, -7.64), (x1 + (0.42 if tag == "l" else 0.0), 13.68, -6.96), "steel_dark")
        g.box("body", "hood_foot_" + tag, (x0 + (0.0 if tag == "l" else -0.42), 11.3, -7.64), (x1 + (0.42 if tag == "l" else 0.0), 11.6, -6.96), "steel_dark")
    g.box("body", "hood_top", (7.5, 13.62, -7.63), (8.5, 13.86, -6.97), "steel_dark")
    g.box("body", "front_post", (7.87, 11.3, -7.45), (8.13, 12.9, -7.15), "steel_light")
    tube(g, "muzzle", "tri_lug", 9.0, 0.72, -10.35, -9.4, "steel_dark")
    for i, z in enumerate((-10.1, -9.7)):
        tube(g, "muzzle", f"lug_ring_{i}", 9.0, 0.82, z, z + 0.2, "steel")
    crown(g, "muzzle", "crown", 9.0, 0.66, -10.35)
    # Ejection port with the bolt behind it.
    overlay(g, "body", "port_frame", 9.35, 8.5, 10.2, 2.7, 7.0, "anodized", h=0.1)
    overlay(g, "body", "port", 9.45, 8.7, 10.0, 2.95, 6.75, "recess", h=0.015)
    overlay(g, "action", "bolt_face", 9.45, 8.85, 9.85, 3.5, 6.2, "steel_light", h=0.035)
    overlay(g, "action", "bolt_groove", 9.48, 9.25, 9.45, 3.8, 5.9, "recess", h=0.015)
    # Polymer trigger group and magwell.
    bevel(g, "body", "lower", (6.75, 6.0, 0.3), (9.25, 7.85, 11.3), "polymer", c=0.4, edges="bottom")
    bevel(g, "body", "magwell", (6.85, 4.5, 0.6), (9.15, 6.2, 4.3), "polymer", c=0.4, edges={"tl", "tr"}, axis="y")
    bevel(g, "body", "magwell_lip", (6.7, 4.4, 0.45), (9.3, 4.8, 4.45), "polymer", c=0.4, edges={"tl", "tr"}, axis="y")
    trigger_guard(g, "body", 4.6, 8.8, 3.6, 6.1, "polymer", width=1.1, thick=0.38)
    trigger(g, "body", 5.9, 6.0, 4.1, "steel")
    selector(g, "body", 6.75, 6.95, 8.7)
    selector(g, "body", 9.25, 6.95, 8.7)
    sides(pin, g, "body", "lower_pin_front", 1.25, 7.15, 1.1)
    sides(pin, g, "body", "lower_pin_rear", 1.25, 7.15, 10.7)
    g.box("body", "paddle_release", (7.5, 3.9, 4.3), (8.5, 4.7, 4.7), "serrated")
    pivot = pistol_grip(g, "body", 7.9, 6.0, length=2.8, depth=7.0, width=2.3, mat="grip")
    stick_mag(g, "magazine", 4.8, 1.0, 3.9, straight=4.6, curved=4.4, mat="steel_dark", base_mat="polymer", width=1.7, ribs=2)
    # Collapsing stock: twin rails and a curved steel butt.
    bevel(g, "stock", "stock_block", (6.75, 7.8, 11.6), (9.25, 10.7, 13.0), "steel_dark", c=0.6, edges="top")
    for tag, x0, x1 in (("l", 6.75, 7.15), ("r", 8.85, 9.25)):
        g.box("stock", "stock_rail_" + tag, (x0, 8.7, 13.0), (x1, 9.4, 21.2), "steel")
        for i in range(3):
            side = 6.75 if tag == "l" else 9.25
            overlay(g, "stock", f"rail_notch_{tag}_{i}", side, 8.8, 9.05, 14.0 + i * 1.6, 14.6 + i * 1.6, "recess", h=0.015)
    g.box("stock", "stock_latch", (7.4, 7.4, 12.3), (8.6, 7.9, 13.5), "serrated")
    bevel(g, "stock", "butt_frame", (6.65, 5.6, 20.7), (9.35, 10.4, 21.4), "steel_dark", c=0.5, edges={"tf", "bf"}, axis="x")
    butt_pad(g, "stock", 21.4, 5.4, 10.6, width=2.8)
    sling_loop(g, "body", "sling_front", 9.35, 9.3, -0.5)
    rear_center = 12.9
    aperture_rear_sight(g, "sights", rail_top, 10.1, rear_center)
    long_gun(g, pivot, sight=[8, rear_center, 10.1], muzzle=[8, 9.0, -10.5], left_hand=[8, 7.0, -4.2],
             mounts={"optic": [8, rail_top, 6.0], "muzzle": [8, 9.0, -9.4], "underbarrel": [8, 7.2, -4.6],
                     "stock": [8, 9.0, 11.6], "magazine": [8, 4.8, 2.4]},
             pivots={"action": [8, 10.1, -6.0], "magazine": [8, 4.8, 2.4]}, hip=[0.29, -0.33, -0.56], ads=0.27,
             flash=0.8, eject=[9.6, 9.3, 4.8])
    return g


# ==================================================================================================================
# Spectre PDW: bullpup personal defence weapon
# ==================================================================================================================

def spectre_pdw():
    g = Gun("spectre_pdw", "bullpup", scale=0.54)
    # One-piece olive shell with deep bevels, a darker spine and moulded recesses.
    bevel(g, "body", "shell", (6.35, 6.4, -4.8), (9.65, 11.2, 14.4), "olive", c=0.9)
    sides(overlay, g, "body", "shell_line", 1.65, 7.55, 7.7, -4.4, 8.4, "olive_dark", h=0.015)
    sides(overlay, g, "body", "shell_step", 1.65, 7.7, 9.9, -4.4, 0.6, "olive_dark", h=0.06)
    sides(overlay, g, "body", "shell_vent", 1.71, 8.1, 9.5, -4.0, 0.2, "vent", h=0.02)
    # Polymer nose, tapering to the barrel.
    bevel(g, "body", "nose", (6.6, 7.0, -8.0), (9.4, 10.8, -4.8), "polymer", c=0.8)
    bevel(g, "body", "nose_tip", (6.95, 7.5, -8.9), (9.05, 10.2, -8.0), "polymer", c=0.6)
    tube(g, "body", "barrel", 8.8, 0.55, -10.6, -8.7, "steel")
    tube(g, "muzzle", "comp", 8.8, 0.75, -11.9, -10.4, "steel_dark")
    ports(g, "muzzle", "comp_port_a", 8.8, 0.75, -11.6, 0.35, 0.6)
    ports(g, "muzzle", "comp_port_b", 8.8, 0.75, -11.0, 0.35, 0.6)
    crown(g, "muzzle", "crown", 8.8, 0.7, -11.9)
    rail_top = picatinny(g, "body", "top_rail", 11.2, -4.0, 9.4)
    # Raked fore-grip with a hand stop.
    fore = ("x", 22.5, (8, 7.2, -6.6))
    g.box("body", "vfg", (7.35, 2.2, -7.6), (8.65, 7.4, -5.5), "polymer", rot=fore)
    g.box("body", "vfg_round", (7.1, 2.3, -7.4), (8.9, 7.3, -5.7), "polymer", rot=fore)
    g.box("body", "vfg_panel", (7.0, 2.9, -7.15), (9.0, 6.6, -5.95), "grip", rot=fore)
    g.box("body", "vfg_cap", (7.0, 1.95, -7.7), (9.0, 2.35, -5.4), "polymer", rot=fore)
    bevel(g, "body", "vfg_stop", (7.0, 6.2, -8.6), (9.0, 7.2, -7.6), "polymer", c=0.4, edges={"bf"}, axis="x")
    sides(overlay, g, "body", "accent_stripe", 1.65, 10.0, 10.2, 1.4, 14.0, "accent", h=0.03)
    # Ejection port at the rear, bolt visible inside.
    overlay(g, "body", "port_frame", 9.65, 8.2, 9.9, 8.7, 12.6, "polymer", h=0.08)
    overlay(g, "body", "port", 9.73, 8.4, 9.7, 8.95, 12.35, "recess", h=0.015)
    overlay(g, "action", "bolt_face", 9.73, 8.55, 9.55, 9.4, 11.8, "steel_light", h=0.03)
    for tag, x0, x1 in (("l", 5.75, 6.4), ("r", 9.6, 10.25)):
        bevel(g, "action", "ch_" + tag, (x0, 9.15, 1.4), (x1, 9.85, 2.6), "serrated_steel", c=0.2, edges={"tf", "bf"}, axis="x")
    sides(overlay, g, "body", "ch_slot", 1.65, 9.35, 9.65, 1.0, 6.6, "recess", h=0.02)
    trigger_guard(g, "body", -3.0, 1.6, 3.4, 6.5, "polymer", width=1.1, thick=0.4)
    trigger(g, "body", -1.5, 6.5, 4.4, "steel")
    selector(g, "body", 6.35, 8.35, 5.6)
    selector(g, "body", 9.65, 8.35, 5.6)
    pivot = pistol_grip(g, "body", 1.0, 6.4, length=2.8, depth=7.0, width=2.3, mat="grip")
    bevel(g, "body", "magwell", (6.65, 5.4, 5.3), (9.35, 6.9, 10.8), "olive", c=0.45, edges={"tl", "tr", "bl", "br"}, axis="y")
    g.box("body", "mag_release", (7.5, 5.2, 10.8), (8.5, 6.2, 11.2), "serrated")
    # Butt: swept toe, cheek rest and pad.
    segment(g, "body", "butt_strut", 7.6, 10.9, 4.0, 45, 1.3, 2.6, "olive")
    bevel(g, "body", "butt", (6.4, 3.6, 12.9), (9.6, 7.2, 15.2), "olive", c=0.5, edges={"tl", "tr"}, axis="y")
    bevel(g, "body", "butt_upper", (6.4, 6.6, 14.2), (9.6, 11.0, 15.2), "olive", c=0.8, edges="top")
    bevel(g, "body", "butt_cheek", (6.6, 10.4, 10.2), (9.4, 11.45, 15.0), "polymer", c=0.6, edges="top")
    butt_pad(g, "body", 15.2, 3.4, 11.2, width=3.1)
    sling_loop(g, "body", "sling_rear", 9.6, 5.2, 14.0)
    sides(pin, g, "body", "shell_pin_a", 1.65, 8.0, 13.6)
    sides(pin, g, "body", "shell_pin_b", 1.65, 7.0, 3.6, size=0.75)
    # Translucent magazine showing the rounds.
    g.box("magazine", "mag_core", (7.2, 0.8, 6.2), (8.8, 5.8, 10.0), "polymer_grey")
    g.box("magazine", "mag", (6.95, 0.8, 6.5), (9.05, 5.8, 9.7), "polymer_grey")
    sides(overlay, g, "magazine", "mag_window", 1.05, 1.5, 5.0, 7.0, 9.2, "recess", h=0.02)
    for i in range(4):
        y = 1.7 + i * 0.82
        sides(overlay, g, "magazine", f"mag_round_{i}", 1.05, y, y + 0.6, 7.6, 9.0, "brass", h=0.04)
        sides(overlay, g, "magazine", f"mag_tip_{i}", 1.05, y + 0.12, y + 0.48, 7.15, 7.6, "copper", h=0.04)
    g.box("magazine", "mag_base", (6.8, 0.3, 6.0), (9.2, 0.85, 10.25), "polymer")
    g.box("magazine", "mag_base_lip", (7.05, 0.1, 6.3), (8.95, 0.3, 9.95), "rubber")
    rear_center = rail_top + 1.3
    aperture_rear_sight(g, "sights", rail_top, 8.4, rear_center)
    folding_front_sight(g, "sights", rail_top, -3.4)
    long_gun(g, pivot, sight=[8, rear_center, 8.4], muzzle=[8, 8.8, -12.1], left_hand=[8, 3.2, -6.6],
             mounts={"optic": [8, rail_top, 3.0], "muzzle": [8, 8.8, -10.4], "underbarrel": [8, 7.2, -6.6],
                     "stock": [8, 6.4, 16.0], "magazine": [8, 5.6, 8.1]},
             pivots={"action": [8, 10, 2.4], "magazine": [8, 5.6, 8.1]}, hip=[0.28, -0.33, -0.55], ads=0.27, flash=0.8,
             eject=[9.9, 9.1, 10.6])
    return g


# ==================================================================================================================
# Raven AK: stamped-receiver 7.62 rifle with wood furniture
# ==================================================================================================================

def raven_ak():
    g = Gun("raven_ak", "rifle", scale=0.5)
    # Stamped receiver with trunnion rivets, a pressed magazine dimple and a rounded, ribbed dust cover.
    bevel(g, "body", "receiver", (6.7, 6.9, 1.6), (9.3, 10.0, 14.2), "steel_dark", c=0.25, edges="bottom")
    sides(overlay, g, "body", "receiver_lip", 1.3, 9.7, 10.0, 1.6, 14.2, "steel_dark", h=0.1)
    bevel(g, "body", "dust_cover", (6.85, 9.9, 3.0), (9.15, 10.95, 14.6), "steel_dark", c=0.62, edges="top")
    for i, z in enumerate((4.6, 6.8, 9.0, 11.2)):
        bevel(g, "body", f"dust_rib_{i}", (6.76, 9.95, z), (9.24, 11.03, z + 0.7), "steel_dark", c=0.64, edges="top")
    for i, (y, z) in enumerate(((7.6, 2.4), (9.1, 2.4), (7.6, 3.6), (7.6, 12.6), (9.1, 13.5))):
        sides(pin, g, "body", f"rivet_{i}", 1.3, y, z, size=0.75, mat="pin")
    sides(overlay, g, "body", "mag_dimple", 1.3, 7.3, 8.7, 4.4, 6.4, "steel_dark", h=0.1)
    overlay(g, "body", "marking", 6.7, 7.4, 9.4, 7.0, 13.0, "steel_dark", h=0.02, decal="RAVEN@0.2,0.5")
    overlay(g, "body", "port", 9.3, 8.0, 9.0, 5.6, 9.9, "recess", h=0.02)
    # Right-side safety lever and the reciprocating bolt carrier with its charging handle.
    overlay(g, "body", "safety_lever", 9.4, 9.1, 9.5, 5.9, 12.6, "steel", h=0.14)
    overlay(g, "body", "safety_paddle", 9.4, 8.7, 9.6, 5.1, 6.0, "serrated_steel", h=0.22)
    pin(g, "body", "safety_pivot", 9.54, 9.3, 12.4, size=0.75)
    overlay(g, "action", "carrier", 9.32, 8.15, 8.85, 6.3, 9.5, "steel_light", h=0.03)
    g.box("action", "charging_handle", (9.3, 8.25, 6.4), (10.3, 8.7, 6.95), "steel")
    knob(g, "action", "charging_knob", 10.2, 10.7, 8.48, 6.68, 0.36, "steel_light")
    # Front trunnion, gas tube and two-piece wood handguard.
    bevel(g, "body", "front_trunnion", (6.75, 7.2, 0.8), (9.25, 10.6, 1.8), "steel_dark", c=0.4)
    bevel(g, "body", "rear_sight_base", (7.05, 10.3, -0.2), (8.95, 11.2, 3.0), "steel_dark", c=0.3, edges="top")
    tube(g, "body", "gas_tube", 10.55, 0.48, -9.0, -0.2, "steel_dark")
    bevel(g, "body", "hg_upper", (7.0, 9.8, -6.6), (9.0, 11.35, -0.4), "wood", c=0.5, edges="top")
    for i, z in enumerate((-5.6, -4.1, -2.6)):
        sides(overlay, g, "body", f"hg_upper_vent_{i}", 1.0, 10.2, 10.7, z, z + 0.9, "recess", h=0.02)
    bevel(g, "body", "hg_lower", (6.6, 6.6, -7.2), (9.4, 9.9, 0.6), "wood", c=0.75)
    bevel(g, "body", "hg_swell", (6.38, 7.1, -5.8), (9.62, 9.3, -1.0), "wood", c=0.4)
    sides(overlay, g, "body", "hg_finger", 1.62, 8.0, 8.35, -5.4, -1.4, "wood_dark", h=0.015)
    bevel(g, "body", "hg_ferrule", (6.5, 6.5, -7.7), (9.5, 10.0, -7.15), "steel_dark", c=0.75)
    bevel(g, "body", "hg_retainer", (6.5, 6.5, 0.45), (9.5, 10.1, 1.0), "steel_dark", c=0.75)
    overlay(g, "body", "retainer_lever", 9.5, 7.4, 9.0, 0.5, 0.95, "steel", h=0.2)
    # Barrel, gas block with cleaning rod, front sight block.
    tube(g, "body", "barrel", 8.7, 0.56, -13.8, -7.2, "steel_dark")
    bevel(g, "body", "gas_block", (7.35, 8.0, -9.9), (8.65, 11.1, -8.6), "steel_dark", c=0.4)
    segment(g, "body", "gas_block_ramp", 10.4, -9.7, 1.6, 45, 0.6, 1.1, "steel_dark")
    tube(g, "body", "cleaning_rod", 7.45, 0.2, -13.1, -7.2, "steel_light")
    bevel(g, "body", "fsb_base", (7.3, 7.7, -12.8), (8.7, 10.1, -11.3), "steel_dark", c=0.4)
    for tag, x0, x1 in (("l", 7.1, 7.42), ("r", 8.58, 8.9)):
        g.box("body", "fsb_ear_" + tag, (x0, 9.9, -12.55), (x1, 12.4, -11.45), "steel_dark")
        g.box("body", "fsb_ear_tip_" + tag, (x0, 12.4, -12.35), (x1, 12.95, -11.65), "steel_dark")
    g.box("body", "fsb_drum", (7.42, 9.9, -12.4), (8.58, 10.5, -11.6), "steel_dark")
    g.box("body", "fsb_post", (7.87, 10.4, -12.13), (8.13, 12.55, -11.87), "steel_light")
    g.box("body", "bayonet_lug", (7.7, 7.1, -12.5), (8.3, 7.8, -11.5), "steel_dark")
    # Slant muzzle brake (muzzle part).
    tube(g, "muzzle", "brake", 8.7, 0.76, -15.3, -13.6, "steel_dark")
    tube(g, "muzzle", "brake_collar", 8.7, 0.84, -14.0, -13.56, "steel")
    g.box("muzzle", "brake_lip", (7.4, 7.95, -15.7), (8.6, 8.35, -15.2), "steel_dark")
    ports(g, "muzzle", "brake_port", 8.7, 0.76, -14.9, 0.6, 0.5, where="tlr")
    crown(g, "muzzle", "crown", 8.7, 0.62, -15.4)
    # Rear tangent sight.
    segment(g, "sights", "leaf", 12.05, 0.0, 2.7, 0, 0.45, 1.4, "steel")
    g.box("sights", "leaf_base", (7.25, 11.1, 0.1), (8.75, 11.7, 2.8), "steel_dark")
    g.box("sights", "notch_block", (7.25, 11.6, 0.15), (8.75, 12.15, 0.7), "steel_dark")
    g.box("sights", "notch_l", (7.25, 12.1, 0.2), (7.8, 12.8, 0.65), "steel_dark")
    g.box("sights", "notch_r", (8.2, 12.1, 0.2), (8.75, 12.8, 0.65), "steel_dark")
    g.box("sights", "slider", (7.1, 11.72, 1.4), (8.9, 12.2, 2.0), "serrated")
    # Fire controls, bakelite grip and the curved magazine.
    trigger_guard(g, "body", 7.2, 11.4, 4.9, 6.95, "steel_dark", width=1.0, thick=0.32)
    trigger(g, "body", 8.8, 6.95, 5.2, "steel")
    g.box("body", "mag_release", (7.55, 5.7, 6.85), (8.45, 6.95, 7.2), "steel")
    pivot = pistol_grip(g, "body", 10.8, 6.9, length=2.6, depth=6.8, width=2.2, mat="bakelite", finger_grooves=False,
                        cap_mat="bakelite", core="bakelite")
    stick_mag(g, "magazine", 6.9, 3.0, 6.6, straight=3.2, curved=5.8, width=1.9, mat="bakelite", base_mat="steel_dark", ribs=3)
    g.box("magazine", "mag_lug", (7.4, 6.4, 2.75), (8.6, 6.9, 3.2), "steel_dark")
    # Wood stock with a sloping belly and a steel butt plate.
    bevel(g, "stock", "wrist", (6.9, 6.8, 14.2), (9.1, 9.9, 18.2), "wood", c=0.55)
    segment(g, "stock", "belly", 8.1, 14.8, 6.6, 22.5, 1.2, 2.1, "wood")
    bevel(g, "stock", "butt", (6.8, 5.6, 17.6), (9.2, 9.8, 25.4), "wood", c=0.6)
    bevel(g, "stock", "butt_toe", (6.85, 4.4, 20.1), (9.15, 6.4, 25.4), "wood", c=0.5, edges="bottom")
    g.box("stock", "tang", (7.4, 9.8, 13.6), (8.6, 10.12, 16.6), "steel_dark")
    pin(g, "stock", "tang_screw", 9.1, 8.6, 15.4, size=0.75)
    bevel(g, "stock", "butt_plate", (6.75, 4.3, 25.4), (9.25, 9.9, 26.0), "steel_dark", c=0.6)
    g.box("stock", "trap_door", (7.4, 6.2, 25.98), (8.6, 8.4, 26.08), "steel")
    sling_loop(g, "stock", "sling_rear", 9.15, 5.7, 23.2)
    sling_loop(g, "body", "sling_front", 8.65, 9.2, -9.2)
    long_gun(g, pivot, sight=[8, 12.55, 0.4], muzzle=[8, 8.7, -15.8], left_hand=[8, 6.4, -3.6],
             mounts={"optic": [8, 10.95, 9.0], "muzzle": [8, 8.7, -13.6], "underbarrel": [8, 6.6, -4.0],
                     "stock": [8, 8.6, 14.2], "magazine": [8, 6.9, 4.8]},
             pivots={"action": [8, 8.5, 7.8], "magazine": [8, 6.9, 4.8]}, ads=0.34, eject=[9.7, 8.6, 7.6])
    return g


# ==================================================================================================================
# Mantis BR: tan bullpup battle rifle
# ==================================================================================================================

def mantis_br():
    g = Gun("mantis_br", "bullpup", scale=0.5)
    # Tan chassis with deep bevels over a dark aluminium upper.
    bevel(g, "body", "chassis", (6.35, 6.2, -6.2), (9.65, 10.4, 16.0), "tan", c=0.8, edges="bottom")
    bevel(g, "body", "upper", (6.55, 10.2, -9.6), (9.45, 11.2, 16.0), "anodized", c=0.45, edges="top")
    rail_top = picatinny(g, "body", "top_rail", 11.2, -9.2, 15.8)
    sides(overlay, g, "body", "seam", 1.65, 7.75, 7.92, -5.8, 15.6, "recess", h=0.015)
    sides(overlay, g, "body", "chassis_panel", 1.65, 8.05, 9.3, 3.4, 11.0, "tan", h=0.08)
    sides(overlay, g, "body", "panel_texture", 1.73, 8.3, 9.05, 3.8, 10.6, "tan_grip", h=0.015)
    sides(overlay, g, "body", "cheek", 1.65, 8.3, 10.2, 11.4, 15.8, "polymer", h=0.12)
    # Fore-end: open shroud with M-LOK sides, exposing the gas block.
    bevel(g, "body", "shroud", (6.5, 6.8, -12.2), (9.5, 10.35, -6.2), "tan", c=0.8, edges="bottom")
    sides(overlay, g, "body", "shroud_slots", 1.5, 7.75, 9.65, -11.9, -6.4, "tan_mlok", h=0.03)
    bevel(g, "body", "shroud_nose", (6.75, 7.1, -12.9), (9.25, 10.3, -12.2), "anodized", c=0.7)
    segment(g, "body", "shroud_lip", 7.6, -7.6, 2.2, 22.5, 0.8, 2.6, "tan")
    bottom_rail(g, "body", "hg_bottom_rail", 6.8, -11.6, -8.2)
    tube(g, "body", "barrel", 8.6, 0.6, -14.6, -12.9, "steel_dark")
    tube(g, "muzzle", "brake", 8.6, 0.84, -15.6, -14.4, "steel_dark")
    ports(g, "muzzle", "brake_port_a", 8.6, 0.84, -15.4, 0.32, 0.8)
    ports(g, "muzzle", "brake_port_b", 8.6, 0.84, -14.9, 0.32, 0.8)
    crown(g, "muzzle", "crown", 8.6, 0.76, -15.6)
    # Ambidextrous charging handle (action) and forward ejection chute.
    for tag, x0, x1 in (("l", 5.65, 6.4), ("r", 9.6, 10.35)):
        bevel(g, "action", "ch_" + tag, (x0, 9.5, -4.6), (x1, 10.15, -3.3), "serrated_steel", c=0.2, edges={"tf", "bf"}, axis="x")
    sides(overlay, g, "body", "ch_slot", 1.65, 9.7, 9.95, -5.4, 2.4, "recess", h=0.02)
    overlay(g, "body", "eject_chute", 9.65, 7.95, 9.2, -4.4, 0.8, "anodized", h=0.22)
    overlay(g, "body", "eject_mouth", 9.87, 8.15, 9.0, -4.2, -2.4, "recess", h=0.02)
    overlay(g, "body", "marking", 6.35, 7.95, 9.65, -5.6, 1.8, "tan", h=0.02, decal="MANTIS@0.5,0.5")
    # Grip ahead of the magazine, trigger linkage housing.
    trigger_guard(g, "body", -3.4, 1.6, 3.1, 6.3, "tan", width=1.2, thick=0.42)
    trigger(g, "body", -1.9, 6.3, 4.2, "steel")
    pivot = pistol_grip(g, "body", 1.0, 6.2, length=2.9, depth=7.0, width=2.3, mat="tan_grip", cap_mat="polymer", core="tan")
    selector(g, "body", 6.35, 7.05, 2.4)
    selector(g, "body", 9.65, 7.05, 2.4)
    bevel(g, "body", "magwell", (6.65, 4.7, 5.8), (9.35, 6.5, 10.9), "tan", c=0.45, axis="y")
    g.box("body", "mag_release", (7.4, 4.5, 10.9), (8.6, 5.7, 11.25), "serrated")
    stick_mag(g, "magazine", 4.8, 6.6, 10.0, straight=4.8, curved=0.0, width=2.0, window="brass")
    segment(g, "body", "butt_strut", 7.4, 11.2, 4.0, 45, 1.2, 2.6, "tan")
    bevel(g, "body", "butt_stock", (6.45, 3.4, 13.1), (9.55, 7.0, 16.8), "tan", c=0.6, edges={"tl", "tr"}, axis="y")
    g.box("body", "butt_rear", (6.55, 6.8, 15.8), (9.45, 11.1, 16.8), "tan")
    sides(overlay, g, "body", "butt_cell", 1.55, 4.2, 6.2, 14.4, 16.2, "anodized", h=0.05)
    butt_pad(g, "body", 16.8, 3.4, 11.2, width=3.1)
    sling_loop(g, "body", "sling_rear", 9.65, 7.0, 14.9)
    sling_loop(g, "body", "sling_front", 9.45, 10.0, -11.4)
    sides(pin, g, "body", "chassis_pin_a", 1.65, 7.38, 11.8, size=0.75)
    sides(pin, g, "body", "chassis_pin_b", 1.65, 7.38, -5.2, size=0.75)
    rear_center = rail_top + 1.3
    aperture_rear_sight(g, "sights", rail_top, 13.6, rear_center)
    folding_front_sight(g, "sights", rail_top, -8.6)
    long_gun(g, pivot, sight=[8, rear_center, 13.6], muzzle=[8, 8.6, -16.1], left_hand=[8, 6.4, -9.6],
             mounts={"optic": [8, rail_top, 6.0], "muzzle": [8, 8.6, -14.4], "underbarrel": [8, 6.8, -9.6],
                     "stock": [8, 6.2, 17.6], "magazine": [8, 4.8, 8.3]},
             pivots={"action": [8, 9.8, -4.0], "magazine": [8, 4.8, 8.3]}, hip=[0.29, -0.34, -0.55], ads=0.26,
             eject=[10.0, 7.5, -3.9])
    return g


# ==================================================================================================================
# Breacher-12: magazine-fed semi-automatic combat shotgun
# ==================================================================================================================

def breacher_12():
    g = Gun("breacher_12", "shotgun", scale=0.5)
    # Receiver with a bevelled cover, framed port and a long safety lever.
    bevel(g, "body", "receiver", (6.55, 6.8, 2.0), (9.45, 10.0, 14.2), "anodized", c=0.3, edges="bottom")
    bevel(g, "body", "receiver_cover", (6.6, 9.9, 2.6), (9.4, 10.9, 14.4), "anodized", c=0.6, edges="top")
    rail_top = picatinny(g, "body", "top_rail", 10.9, 3.4, 14.0)
    overlay(g, "body", "port_frame", 9.45, 7.75, 9.45, 5.1, 10.3, "anodized", h=0.1)
    overlay(g, "body", "port", 9.55, 7.95, 9.25, 5.35, 10.05, "recess", h=0.015)
    overlay(g, "action", "carrier", 9.55, 8.1, 9.1, 6.0, 9.6, "steel_light", h=0.03)
    g.box("action", "charging_handle", (9.5, 8.35, 6.1), (10.4, 8.95, 6.7), "steel")
    knob(g, "action", "ch_knob", 10.3, 10.95, 8.65, 6.4, 0.55, "polymer", cap="pin_dark")
    overlay(g, "body", "safety_lever", 9.45, 9.55, 9.9, 5.4, 12.4, "steel_dark", h=0.16)
    overlay(g, "body", "safety_tab", 9.45, 9.4, 10.0, 11.8, 12.8, "serrated", h=0.24)
    overlay(g, "body", "marking", 6.55, 7.6, 9.5, 4.8, 13.8, "anodized", h=0.02, decal="BREACHER@0.5,0.5")
    sides(pin, g, "body", "receiver_pin_a", 1.45, 7.6, 3.0)
    pin(g, "body", "receiver_pin_b", 9.45, 7.6, 12.9)
    # Handguard: bevelled core, side rails and a heat-vented lower half.
    bevel(g, "body", "hg_core", (6.55, 6.8, -7.8), (9.45, 10.6, 2.0), "anodized", c=0.75)
    picatinny(g, "body", "hg_rail", 10.6, -7.6, 1.6)
    bottom_rail(g, "body", "hg_bottom_rail", 6.8, -7.4, -1.0)
    for tag, x0, x1, x2 in (("l", 6.2, 6.6, 6.05), ("r", 9.4, 9.8, 9.95)):
        g.box("body", "hg_side_" + tag, (x0, 8.05, -7.3), (x1, 9.35, 1.4), "rail")
        for i in range(9):
            z = -7.1 + i * 0.96
            g.box("body", f"hg_side_{tag}_tooth_{i}", (min(x0, x2), 7.95, z), (max(x1, x2), 9.45, z + 0.5), "rail")
    bevel(g, "body", "hg_cap", (6.65, 6.95, -8.1), (9.35, 10.5, -7.8), "steel_dark", c=0.75)
    # Heavy barrel, gas block and a big ported brake with a toothed breaching crown.
    tube(g, "body", "barrel", 8.7, 0.8, -12.6, -7.8, "steel_dark", fine=True)
    bevel(g, "body", "gas_block", (7.05, 7.6, -9.7), (8.95, 10.5, -8.4), "steel_dark", c=0.5)
    g.box("body", "front_sight", (7.75, 10.3, -9.5), (8.25, 11.5, -8.7), "steel_dark")
    g.box("body", "front_bead", (7.85, 11.5, -9.2), (8.15, 11.9, -8.9), "dot")
    tube(g, "muzzle", "brake", 8.7, 1.12, -15.2, -12.4, "steel_dark")
    tube(g, "muzzle", "brake_collar", 8.7, 1.2, -12.9, -12.36, "serrated")
    for i, z in enumerate((-14.9, -14.1, -13.5)):
        ports(g, "muzzle", f"brake_port_{i}", 8.7, 1.12, z, 0.4, 0.9)
    for i, (dx, dy) in enumerate(((0.75, 0.75), (-0.75, 0.75), (0.75, -0.75), (-0.75, -0.75), (0, 0.95), (0, -0.95), (0.95, 0), (-0.95, 0))):
        g.box("muzzle", f"tooth_{i}", (8 + dx - 0.18, 8.7 + dy - 0.18, -15.65), (8 + dx + 0.18, 8.7 + dy + 0.18, -15.2), "steel")
    crown(g, "muzzle", "crown", 8.7, 0.95, -15.2, bore=0.62)
    # Big box magazine with a window showing the shells.
    trigger_guard(g, "body", 7.4, 11.6, 4.5, 6.9, "polymer", width=1.1, thick=0.4)
    trigger(g, "body", 8.9, 6.8, 4.9, "steel")
    g.box("body", "mag_release", (7.5, 5.6, 6.5), (8.5, 6.8, 6.95), "serrated")
    pivot = pistol_grip(g, "body", 11.0, 6.8, length=2.8, depth=7.0, width=2.3, mat="grip")
    g.box("magazine", "mag_core", (6.95, 0.6, 1.8), (9.05, 6.8, 6.4), "polymer")
    g.box("magazine", "mag_body", (6.6, 0.6, 2.1), (9.4, 6.8, 6.1), "polymer")
    sides(overlay, g, "magazine", "mag_window", 1.4, 1.2, 6.1, 2.5, 5.7, "recess", h=0.02)
    for i in range(4):
        y = 1.45 + i * 1.15
        sides(overlay, g, "magazine", f"mag_shell_{i}", 1.4, y, y + 0.9, 2.7, 4.8, "shell_red", h=0.06)
        sides(overlay, g, "magazine", f"mag_head_{i}", 1.4, y, y + 0.9, 4.8, 5.5, "brass", h=0.07)
    bevel(g, "magazine", "mag_base", (6.4, -0.05, 1.6), (9.6, 0.65, 6.6), "polymer_grey", c=0.4, axis="y")
    g.box("magazine", "mag_base_pad", (6.9, -0.25, 2.0), (9.1, -0.05, 6.2), "rubber")
    # Side-folding skeleton stock on a hinge block.
    bevel(g, "stock", "hinge", (6.75, 7.2, 14.2), (9.25, 10.4, 15.4), "steel_dark", c=0.5)
    tube(g, "stock", "hinge_pin", 8.8, 0.3, 14.3, 15.3, "steel", cx=9.3)
    bevel(g, "stock", "strut_top", (7.0, 9.2, 15.4), (9.0, 10.3, 24.4), "anodized", c=0.35)
    segment(g, "stock", "strut_diag", 8.9, 15.0, 8.4, 22.5, 0.85, 1.7, "anodized")
    bevel(g, "stock", "strut_rear", (6.95, 4.9, 22.6), (9.05, 10.2, 24.4), "anodized", c=0.5, edges={"bf"}, axis="x")
    bevel(g, "stock", "cheek_pad", (6.8, 10.0, 17.6), (9.2, 10.85, 23.4), "rubber", c=0.4, edges="top")
    butt_pad(g, "stock", 24.4, 4.8, 10.8, width=2.6)
    sling_loop(g, "stock", "sling_rear", 9.0, 7.6, 23.5)
    rear_center = rail_top + 1.3
    aperture_rear_sight(g, "sights", rail_top, 13.2, rear_center)
    long_gun(g, pivot, sight=[8, rear_center, 13.2], muzzle=[8, 8.7, -16.0], left_hand=[8, 6.4, -4.0],
             mounts={"optic": [8, rail_top, 8.8], "muzzle": [8, 8.7, -12.4], "underbarrel": [8, 6.8, -4.6],
                     "stock": [8, 8.8, 14.2], "magazine": [8, 6.8, 4.1]},
             pivots={"action": [8, 8.8, 6.4], "magazine": [8, 6.8, 4.1]}, shell="shotshell", flash=1.3,
             eject=[9.7, 8.8, 7.6])
    return g


# ==================================================================================================================
# Thunderpump: pump-action 12 gauge with walnut furniture
# ==================================================================================================================

def thunderpump():
    g = Gun("thunderpump", "pump", scale=0.5)
    # Blued receiver with a rounded top and a sloping rear.
    bevel(g, "body", "receiver", (6.65, 6.6, 1.0), (9.35, 10.75, 12.0), "blued", c=0.6)
    bevel(g, "body", "receiver_tail", (6.75, 6.7, 12.0), (9.25, 10.2, 12.7), "blued", c=0.6)
    overlay(g, "body", "port", 9.35, 7.7, 9.7, 3.4, 8.6, "recess", h=0.02)
    overlay(g, "action", "bolt_face", 9.37, 7.95, 9.45, 4.2, 8.0, "steel_light", h=0.03)
    overlay(g, "action", "bolt_line", 9.4, 8.6, 8.8, 4.5, 7.7, "recess", h=0.015)
    g.box("body", "loading_port", (7.3, 6.55, 3.0), (8.7, 6.65, 7.6), "recess")
    g.box("body", "shell_lifter", (7.45, 6.5, 3.4), (8.55, 6.62, 7.2), "steel")
    g.box("body", "action_release", (6.95, 6.1, 9.4), (7.35, 6.7, 10.4), "steel")
    knob(g, "body", "safety_button", 6.4, 9.6, 7.5, 11.2, 0.4, "steel", cap="red")
    sides(pin, g, "body", "trigger_pin_a", 1.35, 7.5, 9.8, size=0.75)
    # Side saddle with four shells on the left.
    overlay(g, "body", "saddle", 6.65, 7.2, 9.8, 2.0, 9.6, "polymer", h=0.2)
    for i in range(4):
        z = 2.95 + i * 1.8
        for part, y0, y1, mat, r in (("shell", 7.35, 9.1, "shell_red", 0.52), ("head", 9.1, 9.75, "brass", 0.56), ("rim", 9.75, 9.9, "brass", 0.62)):
            h = r * 0.414
            g.box("body", f"saddle_{part}_{i}", (6.05 - r, y0, z - h), (6.05 + r, y1, z + h), mat)
            g.box("body", f"saddle_{part}_{i}b", (6.05 - h, y0 + 0.005, z - r), (6.05 + h, y1 - 0.005, z + r), mat)
            g.box("body", f"saddle_{part}_{i}c", (6.05 - r, y0 + 0.01, z - h), (6.05 + r, y1 - 0.01, z + h), mat, rot=("y", 45, (6.05, y0, z)))
            g.box("body", f"saddle_{part}_{i}d", (6.05 - h, y0 + 0.015, z - r), (6.05 + h, y1 - 0.015, z + r), mat, rot=("y", 45, (6.05, y0, z)))
    # Long barrel with ventilated rib and bead; magazine tube underneath.
    tube(g, "body", "barrel", 9.2, 0.7, -15.3, 1.0, "blued", fine=True)
    g.box("body", "rib", (7.65, 10.08, -15.2), (8.35, 10.3, 1.0), "serrated")
    for i in range(7):
        z = -14.8 + i * 2.4
        g.box("body", f"rib_post_{i}", (7.8, 9.8, z), (8.2, 10.1, z + 0.7), "blued")
    g.box("body", "fs_base", (7.4, 10.2, -14.9), (8.6, 10.7, -13.7), "blued")
    for tag, x0, x1 in (("l", 7.4, 7.68), ("r", 8.32, 8.6)):
        g.box("body", "fs_ear_" + tag, (x0, 10.6, -14.7), (x1, 12.0, -13.9), "blued")
        g.box("body", "fs_ear_tip_" + tag, (x0, 12.0, -14.5), (x1, 12.3, -14.1), "blued")
    g.box("body", "fs_post", (7.88, 10.7, -14.45), (8.12, 12.0, -14.15), "steel_light")
    g.box("body", "fs_dot", (7.86, 11.55, -14.15), (8.14, 11.9, -14.1), "accent")
    tube(g, "body", "mag_tube", 7.4, 0.62, -12.2, 1.0, "blued", fine=True)
    tube(g, "body", "mag_cap", 7.4, 0.76, -13.2, -12.1, "serrated")
    tube(g, "body", "mag_cap_end", 7.4, 0.5, -13.4, -13.2, "steel_dark")
    bevel(g, "body", "barrel_ring", (7.15, 6.6, -11.9), (8.85, 10.0, -11.3), "steel_dark", c=0.55)
    sling_loop(g, "body", "sling_front", 8.7, 7.4, -12.7)
    crown(g, "muzzle", "crown", 9.2, 0.7, -15.3, "steel", bore=0.68)
    # Pump (action): rounded walnut fore-end with deep grooves, on action bars.
    bevel(g, "action", "pump", (6.45, 5.8, -8.4), (9.55, 8.85, -1.8), "wood", c=0.8)
    for i in range(7):
        z = -7.9 + i * 0.86
        sides(overlay, g, "action", f"pump_groove_{i}", 1.55, 6.65, 8.0, z, z + 0.32, "recess", h=0.015)
    bevel(g, "action", "pump_front", (6.6, 5.95, -8.75), (9.4, 8.7, -8.4), "wood_dark", c=0.75)
    bevel(g, "action", "pump_rear", (6.6, 5.95, -1.8), (9.4, 8.7, -1.45), "wood_dark", c=0.75)
    g.box("action", "action_bar_l", (6.95, 7.4, -1.8), (7.15, 7.9, 3.8), "steel")
    g.box("action", "action_bar_r", (8.85, 7.4, -1.8), (9.05, 7.9, 3.8), "steel")
    # Trigger group and classic walnut stock with a pistol-grip wrist.
    trigger_guard(g, "body", 8.0, 12.6, 4.3, 6.8, "blued", width=1.0, thick=0.34)
    trigger(g, "body", 9.8, 6.7, 4.8, "brass")
    turn = ("x", GRIP_TILT, (8, 6.4, 14.7))
    bevel(g, "stock", "wrist", (6.9, 6.0, 12.6), (9.1, 9.8, 17.0), "wood", c=0.6)
    g.box("stock", "wrist_grip", (7.25, 3.4, 13.2), (8.75, 6.9, 16.2), "wood", rot=turn)
    g.box("stock", "wrist_grip_round", (6.95, 3.4, 13.5), (9.05, 6.9, 15.9), "wood", rot=turn)
    g.box("stock", "grip_check", (6.88, 3.9, 13.8), (9.12, 6.3, 15.6), "wood_check", rot=turn)
    g.box("stock", "grip_cap", (6.95, 3.05, 13.2), (9.05, 3.45, 16.2), "blued", rot=turn)
    segment(g, "stock", "belly", 7.8, 15.6, 6.4, 22.5, 1.2, 2.1, "wood")
    bevel(g, "stock", "butt", (6.8, 5.4, 16.6), (9.2, 9.5, 25.8), "wood", c=0.6)
    bevel(g, "stock", "butt_toe", (6.85, 4.0, 20.9), (9.15, 6.4, 25.8), "wood", c=0.5, edges="bottom")
    sides(overlay, g, "stock", "cheek_line", 1.2, 8.55, 8.7, 18.0, 24.8, "wood_dark", h=0.015)
    bevel(g, "stock", "spacer", (6.78, 3.95, 25.8), (9.22, 9.55, 26.0), "white", c=0.5)
    butt_pad(g, "stock", 26.0, 3.95, 9.6, width=2.4)
    sling_loop(g, "stock", "sling_rear", 9.15, 5.3, 23.2)
    pivot = rot_point([8, 4.9, 14.7], "x", GRIP_TILT, (8, 6.4, 14.7))
    aperture_rear_sight(g, "sights", 10.75, 11.4, 12.0)
    long_gun(g, pivot, sight=[8, 12.0, 11.4], muzzle=[8, 9.2, -15.6], left_hand=[8, 5.9, -5.2],
             mounts={"optic": [8, 10.75, 6.8], "muzzle": [8, 9.2, -15.4], "underbarrel": [8, 6.0, -5.2],
                     "stock": [8, 8.0, 12.6]},
             pivots={"action": [8, 7.4, -5.0], "magazine": [8, 7.4, -12.2]}, shell="shotshell", flash=1.35,
             eject=[9.7, 8.6, 6.0])
    return g


# ==================================================================================================================
# Ghostline M24: bolt-action precision rifle in a tan composite stock
# ==================================================================================================================

def ghostline_m24():
    g = Gun("ghostline_m24", "bolt", scale=0.46)
    # Round receiver with a full-length scope rail.
    tube(g, "body", "receiver", 9.8, 1.15, 3.6, 14.6, "steel_dark", fine=True)
    rail_top = picatinny(g, "body", "rail", 10.95, 3.9, 14.3, width=1.8)
    g.box("body", "port", (9.0, 9.45, 7.0), (9.19, 10.6, 11.2), "recess")
    g.box("body", "recoil_lug", (7.0, 8.4, 3.4), (9.0, 10.6, 3.9), "steel")
    # Bolt (action): body visible in the port, swept handle with a round tactical knob, shroud and cocking indicator.
    g.box("action", "bolt_body", (9.05, 9.6, 7.4), (9.22, 10.4, 11.0), "steel_light")
    for i in range(3):
        g.box("action", f"bolt_flute_{i}", (9.21, 9.68, 7.9 + i * 1.0), (9.235, 10.32, 8.25 + i * 1.0), "recess")
    g.box("action", "bolt_root", (8.9, 9.45, 12.4), (10.2, 10.15, 13.1), "steel")
    g.box("action", "bolt_arm", (9.95, 8.2, 12.5), (10.4, 10.0, 13.0), "steel", rot=("z", 22.5, (10.15, 9.85, 12.75)))
    knob(g, "action", "bolt_knob", 10.35, 11.55, 7.95, 12.75, 0.62, "steel_dark", cap="pin")
    tube(g, "action", "bolt_shroud", 9.8, 0.85, 14.6, 15.6, "steel")
    g.box("action", "cocking_indicator", (7.8, 9.35, 15.6), (8.2, 9.8, 15.85), "red")
    # Heavy fluted barrel and a compact brake.
    tube(g, "body", "barrel", 9.8, 0.7, -13.8, 3.6, "steel_dark", fine=True)
    tube(g, "body", "barrel_shank", 9.8, 0.9, 0.6, 3.6, "steel_dark", fine=True)
    for i, turn in enumerate((0, 45, -45)):
        rot = ("z", turn, (8, 9.8, -6.2)) if turn else None
        g.box("body", f"flute_{i}", (7.86, 10.46, -11.4), (8.14, 10.52, -0.6), "recess", rot=rot)
    for i in (-1, 1):
        g.box("body", f"flute_side_{'l' if i < 0 else 'r'}", (8 + i * 0.7 - 0.02, 9.66, -11.4), (8 + i * 0.7 + 0.02, 9.94, -0.6), "recess")
    tube(g, "muzzle", "brake", 9.8, 0.88, -15.5, -13.6, "steel_dark")
    ports(g, "muzzle", "brake_port_a", 9.8, 0.88, -15.2, 0.45, 0.8, where="lr")
    ports(g, "muzzle", "brake_port_b", 9.8, 0.88, -14.5, 0.45, 0.8, where="lr")
    crown(g, "muzzle", "crown", 9.8, 0.78, -15.5)
    # Composite stock: rounded fore-end with chequering and a bipod rail, bedding block, integral grip.
    bevel(g, "body", "forend", (6.6, 6.5, -7.2), (9.4, 9.45, 3.6), "tan", c=0.8, edges="bottom")
    bevel(g, "body", "forend_tip", (6.85, 6.85, -8.1), (9.15, 9.35, -7.2), "polymer", c=0.7, edges="bottom")
    sides(overlay, g, "body", "check", 1.4, 7.45, 8.9, -5.8, 1.0, "tan_grip", h=0.05)
    g.box("body", "barrel_channel", (7.1, 9.3, -7.6), (8.9, 9.5, 3.4), "recess")
    bottom_rail(g, "body", "bipod_rail", 6.5, -7.0, -3.4, width=1.6)
    bevel(g, "body", "action_bed", (6.5, 5.8, 3.6), (9.5, 9.6, 14.8), "tan", c=0.7, edges="bottom")
    sides(overlay, g, "body", "bed_pillar", 1.5, 6.9, 7.1, 4.4, 14.0, "recess", h=0.015)
    overlay(g, "body", "marking", 6.5, 7.35, 9.3, 4.2, 14.2, "tan", h=0.02, decal="GHOSTLINE@0.5,0.5")
    pin(g, "body", "action_pin", 9.5, 8.6, 13.9)
    g.box("body", "floorplate", (7.2, 5.55, 6.2), (8.8, 5.9, 11.2), "steel_dark")
    trigger_guard(g, "body", 11.0, 15.0, 3.8, 6.0, "steel_dark", width=1.0, thick=0.34)
    trigger(g, "body", 12.6, 5.9, 4.3, "steel")
    bevel(g, "body", "wrist", (6.75, 6.0, 14.8), (9.25, 9.6, 18.0), "tan", c=0.7)
    pivot = pistol_grip(g, "body", 15.0, 6.2, length=2.8, depth=6.2, width=2.3, mat="tan_grip", finger_grooves=False,
                        cap_mat="polymer", tilt=-22.5, core="tan")
    g.box("body", "safety", (7.65, 9.5, 15.7), (8.35, 9.85, 16.7), "serrated_steel")
    sling_loop(g, "body", "sling_front", 9.4, 8.2, -6.6)
    # Butt (stock): thumbhole-style lower line, adjustable cheek riser, spacers, recoil pad.
    bevel(g, "stock", "butt", (6.65, 6.2, 18.0), (9.35, 9.4, 28.2), "tan", c=0.7, edges="top")
    segment(g, "stock", "butt_line", 7.3, 17.6, 5.4, 22.5, 1.0, 2.5, "tan")
    bevel(g, "stock", "butt_toe", (6.7, 4.2, 22.0), (9.3, 6.6, 28.2), "tan", c=0.6, edges="bottom")
    sides(overlay, g, "stock", "butt_panel", 1.35, 6.5, 8.4, 20.8, 26.4, "polymer", h=0.05)
    bevel(g, "stock", "cheek_riser", (6.85, 9.6, 19.4), (9.15, 10.55, 25.8), "polymer", c=0.5, edges="top")
    for z in (20.6, 24.0):
        g.box("stock", f"riser_post_{int(z)}", (7.6, 9.3, z), (8.4, 9.7, z + 0.7), "steel")
    knob(g, "stock", "riser_knob", 9.35, 9.8, 8.95, 22.6, 0.5, "steel_dark", cap="pin")
    for i in range(2):
        bevel(g, "stock", f"spacer_{i}", (6.7, 4.2, 28.2 + i * 0.22), (9.3, 9.4, 28.36 + i * 0.22), "steel_dark" if i else "polymer", c=0.6)
    butt_pad(g, "stock", 28.6, 4.2, 9.4, width=2.5)
    sling_loop(g, "stock", "sling_rear", 9.3, 5.5, 26.6)
    # Back-up iron sights on the rail (hidden under the default scope).
    rear_center = rail_top + 1.2
    aperture_rear_sight(g, "sights", rail_top, 13.4, rear_center)
    folding_front_sight(g, "sights", rail_top, 4.8)
    long_gun(g, pivot, sight=[8, rear_center, 13.4], muzzle=[8, 9.8, -15.8], left_hand=[8, 6.4, -3.0],
             mounts={"optic": [8, rail_top, 9.2], "muzzle": [8, 9.8, -13.6], "underbarrel": [8, 6.4, -5.2],
                     "stock": [8, 7.6, 18.0]},
             pivots={"action": [8, 9.8, 12.75], "magazine": [8, 5.8, 8.7]}, hip=[0.30, -0.36, -0.56], ads=0.26,
             eject=[9.4, 10.2, 9.2])
    return g


# ==================================================================================================================
# Longshot .50: anti-materiel rifle with a skeleton stock and monopod
# ==================================================================================================================

def longshot_50():
    g = Gun("longshot_50", "bolt_mag", scale=0.44)
    bevel(g, "body", "receiver", (6.35, 7.4, 2.0), (9.65, 11.2, 15.0), "anodized", c=0.7)
    rail_top = picatinny(g, "body", "rail", 11.2, -8.0, 14.8, width=2.0)
    overlay(g, "body", "port_frame", 9.65, 8.6, 10.4, 6.0, 11.7, "anodized", h=0.08)
    overlay(g, "body", "port", 9.73, 8.8, 10.2, 6.3, 11.4, "recess", h=0.015)
    overlay(g, "body", "marking", 6.35, 8.3, 10.3, 4.0, 13.6, "anodized", h=0.02, decal="LONGSHOT@0.5,0.4")
    overlay(g, "body", "stripe", 6.35, 8.35, 8.5, 3.2, 14.0, "accent", h=0.03)
    overlay(g, "body", "stripe_r", 9.65, 8.35, 8.5, 3.2, 14.0, "accent", h=0.03)
    # Bolt (action): fluted body, straight handle with a ball knob.
    overlay(g, "action", "bolt_body", 9.73, 8.95, 10.05, 6.8, 11.0, "steel_light", h=0.03)
    for i in range(3):
        overlay(g, "action", f"bolt_flute_{i}", 9.76, 9.05, 9.95, 7.3 + i * 1.2, 7.7 + i * 1.2, "recess", h=0.015)
    g.box("action", "bolt_root", (9.6, 9.95, 12.75), (11.1, 10.55, 13.4), "steel")
    knob(g, "action", "bolt_knob", 10.95, 12.1, 10.25, 13.08, 0.72, "polymer", cap="pin")
    tube(g, "action", "bolt_shroud", 9.8, 0.95, 15.0, 16.1, "steel")
    g.box("action", "cocking_indicator", (7.8, 9.6, 16.1), (8.2, 10.0, 16.2), "red")
    # Skeletonised handguard: bevelled shell with open windows on every flat.
    bevel(g, "body", "handguard", (6.5, 7.2, -8.4), (9.5, 11.2, 2.0), "anodized", c=0.9)
    for i, z in enumerate((-7.8, -5.4, -3.0, -0.6)):
        sides(overlay, g, "body", f"hg_cut_{i}", 1.5, 8.3, 10.1, z, z + 1.8, "recess", h=0.015)
        sides(overlay, g, "body", f"hg_cut_barrel_{i}", 1.515, 8.95, 9.75, z, z + 1.8, "steel_dark", h=0.015)
    bevel(g, "body", "hg_cap", (6.6, 7.35, -8.7), (9.4, 11.1, -8.4), "steel_dark", c=0.85)
    bottom_rail(g, "body", "hg_bottom_rail", 7.2, -7.8, -2.6)
    sling_loop(g, "body", "sling_front", 9.5, 9.2, 1.5)
    # Fluted heavy barrel and a two-chamber arrow brake.
    tube(g, "body", "barrel", 9.6, 0.92, -12.9, -8.4, "steel_dark", fine=True)
    for i, turn in enumerate((0, 45, -45)):
        rot = ("z", turn, (8, 9.6, -10.6)) if turn else None
        g.box("body", f"flute_{i}", (7.82, 10.48, -12.4), (8.18, 10.54, -8.8), "recess", rot=rot)
    for s in (-1, 1):
        g.box("body", f"flute_side_{'l' if s < 0 else 'r'}", (8 + s * 0.92 - 0.02, 9.42, -12.4), (8 + s * 0.92 + 0.02, 9.78, -8.8), "recess")
    tube(g, "muzzle", "brake_core", 9.6, 0.8, -15.5, -12.8, "steel_dark")
    for i, z in enumerate((-15.6, -14.35, -13.1)):
        bevel(g, "muzzle", f"brake_baffle_{i}", (6.55, 8.35, z), (9.45, 10.85, z + 0.55), "steel_dark", c=0.6)
        for s, tag in ((-1, "l"), (1, "r")):
            x0, x1 = sorted((8 + s * 1.05, 8 + s * 1.5))
            if i:
                g.box("muzzle", f"brake_fin_{tag}_{i}", (x0, 8.75, z - 0.34), (x1, 10.45, z + 0.1), "steel_dark", rot=("y", 22.5 * s, (8 + s * 1.3, 9.6, z)))
    for y0, y1, tag in ((10.45, 10.85, "top"), (8.35, 8.75, "bottom")):
        g.box("muzzle", "brake_bridge_" + tag, (7.3, y0, -15.4), (8.7, y1, -12.9), "steel_dark")
    crown(g, "muzzle", "brake_face", 9.6, 0.95, -15.62, "steel", bore=0.6)
    # Magazine, fire controls and grip.
    bevel(g, "body", "magwell", (6.5, 6.1, 4.0), (9.5, 7.8, 9.6), "anodized", c=0.5, edges={"tl", "tr"}, axis="y")
    g.box("magazine", "mag_core", (7.2, 2.6, 4.6), (8.8, 6.4, 9.0), "steel_dark")
    g.box("magazine", "mag", (6.85, 2.6, 4.95), (9.15, 6.4, 8.65), "steel_dark")
    for i in range(3):
        sides(overlay, g, "magazine", f"mag_rib_{i}", 1.15, 3.1, 5.9, 5.4 + i * 1.15, 5.8 + i * 1.15, "steel_dark", h=0.1)
    g.box("magazine", "mag_base", (6.7, 2.1, 4.4), (9.3, 2.65, 9.25), "polymer")
    g.box("magazine", "mag_base_pad", (7.0, 1.9, 4.8), (9.0, 2.1, 8.9), "rubber")
    g.box("body", "mag_release", (7.4, 6.1, 9.5), (8.6, 7.1, 9.95), "serrated_steel")
    trigger_guard(g, "body", 10.0, 14.2, 5.0, 7.5, "anodized", width=1.1, thick=0.38)
    trigger(g, "body", 11.6, 7.4, 5.5, "steel")
    pivot = pistol_grip(g, "body", 13.4, 7.4, length=3.0, depth=7.2, width=2.4, mat="grip")
    # Skeleton stock with cheek riser and a rear monopod.
    bevel(g, "stock", "hinge", (6.8, 8.2, 15.0), (9.2, 11.1, 16.4), "steel_dark", c=0.55)
    bevel(g, "stock", "strut_top", (7.0, 9.7, 16.4), (9.0, 11.0, 27.6), "anodized", c=0.4)
    segment(g, "stock", "strut_diag", 9.4, 16.0, 10.4, 22.5, 0.95, 1.7, "anodized")
    bevel(g, "stock", "strut_bottom", (7.05, 4.9, 24.0), (8.95, 6.1, 27.6), "anodized", c=0.4, edges="bottom")
    bevel(g, "stock", "cheek_riser", (6.75, 11.05, 19.2), (9.25, 11.95, 25.8), "polymer", c=0.5, edges="top")
    for z in (20.4, 24.0):
        g.box("stock", f"riser_post_{int(z)}", (7.6, 10.9, z), (8.4, 11.2, z + 0.8), "steel")
    knob(g, "stock", "riser_knob", 9.0, 9.45, 10.35, 22.4, 0.45, "steel", cap="pin_dark")
    bevel(g, "stock", "butt_plate", (6.75, 4.4, 27.4), (9.25, 11.4, 28.4), "anodized", c=0.6)
    butt_pad(g, "stock", 28.4, 4.4, 11.4, width=2.5)
    tube_y = 25.4
    g.box("stock", "monopod", (7.65, 2.4, tube_y - 0.35), (8.35, 5.0, tube_y + 0.35), "steel")
    bevel(g, "stock", "monopod_knob", (7.3, 3.5, tube_y - 0.7), (8.7, 4.1, tube_y + 0.7), "serrated", c=0.4, axis="y")
    bevel(g, "stock", "monopod_foot", (7.1, 1.9, tube_y - 0.9), (8.9, 2.4, tube_y + 0.9), "rubber", c=0.5, axis="y")
    sling_loop(g, "stock", "sling_rear", 9.25, 8.4, 27.9)
    rear_center = rail_top + 1.2
    aperture_rear_sight(g, "sights", rail_top, 14.0, rear_center)
    folding_front_sight(g, "sights", rail_top, -7.2)
    long_gun(g, pivot, sight=[8, rear_center, 14.0], muzzle=[8, 9.6, -15.8], left_hand=[8, 7.0, -4.8],
             mounts={"optic": [8, rail_top, 7.8], "muzzle": [8, 9.6, -12.8], "underbarrel": [8, 7.2, -5.2],
                     "stock": [8, 9.8, 15.0], "magazine": [8, 6.4, 6.8]},
             pivots={"action": [8, 10.3, 13.1], "magazine": [8, 6.4, 6.8]}, hip=[0.31, -0.37, -0.56], ads=0.26,
             flash=1.6, eject=[9.9, 10.0, 8.8])
    return g


# ==================================================================================================================
# Titan-56: belt-fed squad automatic weapon
# ==================================================================================================================

def _cartridge(g, name, x, y, z, length, r):
    """One linked round lying along the barrel axis, tip forward."""
    tube(g, "magazine", name + "_case", y, r, z, z + length * 0.72, "brass", cx=x)
    tube(g, "magazine", name + "_neck", y, r * 0.72, z - length * 0.1, z, "brass", cx=x)
    tube(g, "magazine", name + "_tip", y, r * 0.56, z - length * 0.28, z - length * 0.1, "copper", cx=x)
    g.box("magazine", name + "_link", (x - r - 0.06, y - r * 0.8, z + length * 0.3), (x + r + 0.06, y + r + 0.05, z + length * 0.5), "steel_dark")


def titan_56():
    g = Gun("titan_56", "lmg", scale=0.46)
    bevel(g, "body", "receiver", (6.4, 6.4, 0.0), (9.6, 10.4, 13.4), "anodized", c=0.5, edges="bottom")
    for i, (y, z) in enumerate(((7.4, 0.8), (9.8, 0.8), (7.4, 12.6), (9.8, 12.6), (7.4, 6.6))):
        sides(pin, g, "body", f"rivet_{i}", 1.6, y, z, size=0.75)
    sides(overlay, g, "body", "receiver_rail", 1.6, 9.0, 9.25, 1.4, 12.0, "anodized", h=0.12)
    overlay(g, "body", "port", 9.6, 7.1, 8.2, 5.2, 9.8, "recess", h=0.03)
    overlay(g, "body", "port_door", 9.6, 6.5, 7.1, 5.2, 9.8, "steel_dark", h=0.14)
    overlay(g, "body", "marking", 6.4, 7.0, 8.95, 7.2, 13.0, "anodized", h=0.02, decal="TITAN@0.3,0.7")
    g.box("body", "charging_handle", (9.6, 8.45, 0.9), (10.6, 8.95, 1.5), "steel")
    knob(g, "body", "charging_knob", 10.5, 11.0, 8.7, 1.2, 0.45, "polymer")
    overlay(g, "body", "ch_slot", 9.6, 8.55, 8.85, 0.6, 8.0, "recess", h=0.02)
    # Feed cover (action) with its own rail; hinged at the rear.
    bevel(g, "action", "feed_cover", (6.55, 10.4, 0.6), (9.45, 11.4, 12.6), "anodized", c=0.5, edges="top")
    g.box("action", "cover_latch", (7.2, 10.5, 12.6), (8.8, 11.2, 13.2), "serrated_steel")
    segment(g, "action", "cover_nose", 11.35, 0.0, 0.9, -22.5, 0.5, 2.4, "anodized")
    rail_top = picatinny(g, "action", "cover_rail", 11.4, 2.0, 12.2, width=1.8)
    # Belt feed from the left: feed tray, linked rounds, ammunition box (magazine).
    g.box("body", "feed_tray", (5.7, 9.9, 2.7), (6.5, 10.4, 7.2), "steel_dark")
    g.box("body", "feed_guide", (5.6, 8.9, 6.6), (6.5, 10.4, 7.1), "steel_dark")
    for i in range(4):
        _cartridge(g, f"round_{i}", 5.45 + (0.15 if i == 3 else 0.0) + i * 0.06, 6.95 + i * 0.88, 3.7, 3.4, 0.4)
    bevel(g, "magazine", "box", (5.4, 1.6, 2.4), (9.6, 6.1, 8.6), "olive", c=0.5, axis="y")
    bevel(g, "magazine", "box_lid", (5.25, 5.7, 2.25), (9.75, 6.55, 8.75), "olive_dark", c=0.5, axis="y")
    bevel(g, "magazine", "box_foot", (5.3, 1.5, 2.3), (9.7, 1.95, 8.7), "olive_dark", c=0.5, axis="y")
    g.box("magazine", "box_rib_front", (6.2, 2.4, 2.3), (8.8, 5.2, 8.7), "olive_dark")
    for tag, x in (("l", 5.4), ("r", 9.6)):
        overlay(g, "magazine", "box_panel_" + tag, x, 2.3, 5.3, 3.2, 7.8, "olive", h=0.1)
        overlay(g, "magazine", "box_stencil_" + tag, x - 0.1 if tag == "l" else x + 0.1, 2.7, 4.6, 3.3, 7.7, "olive", h=0.02, decal="5.56@0.5,0.5")
    overlay(g, "magazine", "box_latch", 9.6, 4.9, 6.0, 5.0, 6.0, "steel", h=0.25)
    # Barrel group: vented heat shield, ribbed handguard, carry handle, folded bipod, front sight tower.
    tube(g, "body", "barrel", 9.0, 0.66, -14.4, 0.0, "steel_dark", fine=True)
    bevel(g, "body", "heat_shield", (7.0, 9.2, -6.2), (9.0, 10.3, 0.0), "steel_dark", c=0.45, edges="top")
    g.box("body", "heat_shield_vents", (7.5, 10.28, -5.9), (8.5, 10.33, -0.4), "vent")
    bevel(g, "body", "handguard", (6.55, 6.8, -6.4), (9.45, 9.2, 0.0), "polymer", c=0.6, edges="bottom")
    for i in range(6):
        z = -6.0 + i * 1.0
        sides(overlay, g, "body", f"hg_rib_{i}", 1.45, 7.5, 9.0, z, z + 0.45, "polymer", h=0.1)
    tube(g, "body", "gas_tube", 7.7, 0.45, -11.0, -6.4, "steel_dark")
    bevel(g, "body", "gas_block", (7.05, 7.0, -11.6), (8.95, 9.9, -10.4), "steel_dark", c=0.5)
    bevel(g, "body", "handle_post", (7.6, 9.8, -3.7), (8.4, 11.7, -2.7), "steel_dark", c=0.25, edges={"tf"}, axis="x")
    tube(g, "body", "handle_bar", 11.95, 0.5, -5.4, -0.9, "polymer")
    for i in range(4):
        tube(g, "body", f"handle_ring_{i}", 11.95, 0.55, -5.0 + i * 1.0, -4.6 + i * 1.0, "rubber")
    bevel(g, "body", "bipod_clamp", (7.0, 6.5, -12.7), (9.0, 8.4, -11.6), "steel_dark", c=0.4, edges="bottom")
    for tag, x in (("l", 7.4), ("r", 8.6)):
        tube(g, "body", "bipod_leg_" + tag, 7.05, 0.26, -11.6, -4.9, "steel", cx=x)
        tube(g, "body", "bipod_sleeve_" + tag, 7.05, 0.34, -11.55, -8.4, "steel_dark", cx=x)
        g.box("body", "bipod_foot_" + tag, (x - 0.42, 6.6, -5.0), (x + 0.42, 7.5, -4.3), "rubber")
    g.box("body", "fs_tower", (7.6, 9.4, -13.6), (8.4, 11.2, -12.8), "steel_dark")
    for tag, x0, x1 in (("l", 7.15, 7.45), ("r", 8.55, 8.85)):
        g.box("body", "fs_ear_" + tag, (x0, 10.9, -13.5), (x1, 13.2, -12.9), "steel_dark")
        g.box("body", "fs_ear_tip_" + tag, (x0, 13.2, -13.4), (x1, 13.7, -13.0), "steel_dark")
    g.box("body", "fs_bridge", (7.15, 10.7, -13.5), (8.85, 11.1, -12.9), "steel_dark")
    rear_center = rail_top + 1.1
    g.box("body", "fs_post", (7.86, 11.0, -13.34), (8.14, rear_center, -13.06), "steel_light")
    tube(g, "muzzle", "flash_hider", 9.0, 0.82, -15.55, -14.3, "steel_dark")
    tube(g, "muzzle", "fh_collar", 9.0, 0.9, -14.6, -14.26, "steel")
    ports(g, "muzzle", "fh_slot", 9.0, 0.82, -15.4, 0.72, 0.42, where="lrtb")
    crown(g, "muzzle", "crown", 9.0, 0.76, -15.6)
    # Fire controls.
    trigger_guard(g, "body", 8.2, 12.4, 3.6, 6.6, "anodized", width=1.2, thick=0.4)
    trigger(g, "body", 9.7, 6.5, 4.4, "steel")
    pivot = pistol_grip(g, "body", 11.6, 6.4, length=3.0, depth=7.2, width=2.4, mat="grip")
    # Polymer stock with an open window, shoulder rest and metal braces.
    bevel(g, "stock", "stock_neck", (6.8, 6.8, 13.4), (9.2, 10.0, 16.6), "polymer", c=0.6)
    bevel(g, "stock", "stock_top", (6.75, 8.1, 16.4), (9.25, 10.0, 25.2), "polymer", c=0.5, edges="top")
    segment(g, "stock", "stock_lower", 7.6, 15.8, 7.4, 22.5, 1.1, 2.2, "polymer")
    bevel(g, "stock", "stock_rear", (6.75, 4.6, 21.4), (9.25, 8.3, 25.2), "polymer", c=0.6, edges={"tl", "tr"}, axis="y")
    sides(overlay, g, "stock", "stock_panel", 1.25, 8.4, 9.4, 17.4, 24.4, "stipple", h=0.05)
    g.box("stock", "shoulder_rest", (7.2, 10.0, 22.8), (8.8, 10.3, 25.2), "steel_dark")
    butt_pad(g, "stock", 25.2, 4.6, 10.4, width=2.5)
    sling_loop(g, "stock", "sling_rear", 9.25, 6.2, 23.8)
    aperture_rear_sight(g, "sights", rail_top, 11.6, rear_center)
    long_gun(g, pivot, sight=[8, rear_center, 11.6], muzzle=[8, 9.0, -15.9], left_hand=[8, 6.8, -3.6],
             mounts={"optic": [8, rail_top, 7.4], "muzzle": [8, 9.0, -14.3], "underbarrel": [8, 6.8, -8.0],
                     "stock": [8, 8.3, 13.4]},
             pivots={"action": [8, 10.9, 12.6], "magazine": [8, 6.4, 5.5]}, hip=[0.30, -0.37, -0.55], ads=0.27,
             eject=[9.8, 7.5, 7.5])
    return g


# ==================================================================================================================
# Bulwark-762: general-purpose machine gun
# ==================================================================================================================

def bulwark_762():
    g = Gun("bulwark_762", "lmg", scale=0.45)
    bevel(g, "body", "receiver", (6.5, 7.0, 0.0), (9.5, 10.2, 13.6), "blued", c=0.35, edges="bottom")
    for i, (y, z) in enumerate(((7.75, 0.8), (9.6, 0.8), (7.75, 12.8), (9.6, 12.8), (7.75, 3.4))):
        sides(pin, g, "body", f"rivet_{i}", 1.5, y, z, size=0.75)
    overlay(g, "body", "receiver_rib", 6.5, 8.55, 8.85, 1.4, 12.4, "blued", h=0.14)
    overlay(g, "body", "port", 9.5, 7.3, 8.4, 5.4, 10.0, "recess", h=0.03)
    overlay(g, "body", "port_lip", 9.5, 7.05, 7.3, 5.2, 10.2, "steel", h=0.14)
    g.box("body", "charging_handle", (9.5, 7.45, 10.7), (10.7, 7.95, 11.3), "steel")
    knob(g, "body", "charging_knob", 10.6, 11.1, 7.7, 11.0, 0.45, "wood_dark")
    # Feed cover (action): bevelled lid with pressed cross ribs.
    bevel(g, "action", "feed_cover", (6.65, 10.2, 0.4), (9.35, 11.2, 11.4), "blued", c=0.5, edges="top")
    for i, z in enumerate((3.4, 5.0, 6.6, 8.2, 9.8)):
        bevel(g, "action", f"cover_rib_{i}", (6.95, 11.0, z), (9.05, 11.45, z + 0.7), "blued", c=0.25, edges={"tf", "tk"}, axis="x")
    g.box("action", "cover_latch", (7.3, 10.3, 11.4), (8.7, 11.0, 12.1), "serrated_steel")
    # Belt from the right into the feed tray; ammunition box below (magazine).
    g.box("body", "feed_tray", (9.4, 9.8, 2.3), (10.3, 10.25, 6.8), "blued")
    g.box("body", "feed_guide", (9.4, 8.8, 6.3), (10.4, 10.25, 6.8), "blued")
    for i in range(4):
        _cartridge(g, f"round_{i}", 10.55 - i * 0.09, 7.3 + i * 0.86, 3.4, 3.6, 0.4)
    bevel(g, "magazine", "box", (6.4, 1.6, 2.2), (10.6, 6.3, 8.2), "olive", c=0.4, axis="y")
    bevel(g, "magazine", "box_lid", (6.25, 6.0, 2.05), (10.75, 6.85, 8.35), "olive_dark", c=0.4, axis="y")
    bevel(g, "magazine", "box_foot", (6.3, 1.5, 2.1), (10.7, 1.95, 8.3), "olive_dark", c=0.4, axis="y")
    for tag, x in (("l", 6.4), ("r", 10.6)):
        overlay(g, "magazine", "box_panel_" + tag, x, 2.4, 5.5, 2.9, 7.5, "olive", h=0.1)
        overlay(g, "magazine", "box_stencil_" + tag, x - 0.1 if tag == "l" else x + 0.1, 2.8, 4.8, 3.0, 7.4, "olive", h=0.02, decal="7.62@0.5,0.5")
    g.box("magazine", "box_handle", (7.6, 6.8, 4.2), (9.4, 7.1, 6.2), "steel_dark")
    # Fluted barrel, gas tube, side carry handle, folded bipod, front sight tower and conical flash hider.
    tube(g, "body", "barrel", 9.0, 0.7, -14.0, 0.0, "blued", fine=True)
    for i, turn in enumerate((0, 45, -45)):
        rot = ("z", turn, (8, 9.0, -5.3)) if turn else None
        g.box("body", f"flute_{i}", (7.86, 9.66, -9.8), (8.14, 9.72, -0.8), "recess", rot=rot)
    for s in (-1, 1):
        g.box("body", f"flute_side_{'l' if s < 0 else 'r'}", (8 + s * 0.7 - 0.02, 8.86, -9.8), (8 + s * 0.7 + 0.02, 9.14, -0.8), "recess")
    tube(g, "body", "gas_tube", 7.4, 0.48, -11.0, 0.0, "blued")
    bevel(g, "body", "gas_block", (7.05, 6.8, -11.6), (8.95, 9.9, -10.4), "steel_dark", c=0.5)
    knob(g, "body", "gas_regulator", 6.7, 9.3, 7.4, -11.0, 0.42, "steel", cap="pin_dark")
    bevel(g, "body", "barrel_lock", (6.75, 6.95, -1.0), (9.25, 10.1, 0.0), "blued", c=0.6)
    bevel(g, "body", "handle_clamp", (6.9, 8.0, -4.0), (9.1, 10.0, -3.0), "steel_dark", c=0.6)
    g.box("body", "handle_arm", (5.7, 8.75, -3.85), (7.0, 9.25, -3.15), "steel_dark")
    bevel(g, "body", "handle_grip", (5.2, 8.45, -7.0), (6.2, 9.55, -2.6), "wood_dark", c=0.35)
    bevel(g, "body", "bipod_clamp", (7.0, 6.3, -12.7), (9.0, 8.4, -11.6), "steel_dark", c=0.4, edges="bottom")
    for tag, x in (("l", 7.35), ("r", 8.65)):
        tube(g, "body", "bipod_leg_" + tag, 6.75, 0.27, -11.6, -5.4, "steel", cx=x)
        g.box("body", "bipod_foot_" + tag, (x - 0.42, 6.3, -5.6), (x + 0.42, 7.2, -5.0), "steel_dark")
    g.box("body", "fs_tower", (7.55, 9.4, -13.2), (8.45, 10.8, -12.2), "steel_dark")
    g.box("body", "fs_bridge", (7.15, 10.4, -13.05), (8.85, 10.8, -12.35), "steel_dark")
    for tag, x0, x1 in (("l", 7.15, 7.45), ("r", 8.55, 8.85)):
        g.box("body", "fs_ear_" + tag, (x0, 10.6, -13.05), (x1, 12.8, -12.35), "steel_dark")
        g.box("body", "fs_ear_tip_" + tag, (x0, 12.8, -12.9), (x1, 13.3, -12.5), "steel_dark")
    g.box("body", "fs_post", (7.86, 10.7, -12.84), (8.14, 12.85, -12.56), "steel_light")
    tube(g, "muzzle", "flash_hider", 9.0, 0.78, -14.6, -13.8, "steel_dark")
    tube(g, "muzzle", "flash_hider_cone", 9.0, 0.9, -15.2, -14.6, "steel_dark")
    tube(g, "muzzle", "flash_hider_bell", 9.0, 1.02, -15.6, -15.2, "steel_dark")
    ports(g, "muzzle", "fh_slot", 9.0, 0.78, -14.55, 0.5, 0.42)
    crown(g, "muzzle", "crown", 9.0, 1.0, -15.6, bore=0.62)
    # Rear tangent sight on the front of the cover (sights).
    segment(g, "sights", "rs_leaf", 12.0, 0.62, 2.24, 0, 0.35, 1.5, "steel")
    g.box("sights", "rs_base", (7.2, 11.1, 0.6), (8.8, 11.7, 2.9), "steel_dark")
    g.box("sights", "rs_block", (7.1, 11.6, 0.65), (8.9, 12.35, 1.3), "steel_dark")
    g.box("sights", "rs_notch_l", (7.1, 12.3, 0.8), (7.75, 13.2, 1.2), "steel_dark")
    g.box("sights", "rs_notch_r", (8.25, 12.3, 0.8), (8.9, 13.2, 1.2), "steel_dark")
    knob(g, "sights", "rs_drum", 6.85, 7.2, 11.75, 1.9, 0.4, "steel", cap="pin_dark")
    # Fire controls and a skeletal wood stock.
    trigger_guard(g, "body", 8.4, 12.6, 4.2, 7.1, "blued", width=1.1, thick=0.36)
    trigger(g, "body", 9.9, 7.0, 4.8, "steel")
    pivot = pistol_grip(g, "body", 11.8, 7.0, length=2.8, depth=7.0, width=2.3, mat="wood_check", finger_grooves=False,
                        cap_mat="blued", core="wood_dark", medallion="pin_brass")
    bevel(g, "stock", "stock_top", (6.95, 8.2, 13.6), (9.05, 10.0, 25.6), "wood_dark", c=0.55)
    segment(g, "stock", "stock_diag", 8.4, 13.9, 9.6, 22.5, 1.15, 1.9, "wood_dark")
    bevel(g, "stock", "stock_rear", (6.9, 4.4, 22.4), (9.1, 10.0, 25.6), "wood_dark", c=0.55, edges={"tl", "tr"}, axis="y")
    bevel(g, "stock", "butt_plate", (6.8, 4.3, 25.6), (9.2, 10.1, 26.2), "blued", c=0.5)
    g.box("stock", "butt_trap", (7.5, 6.2, 26.18), (8.5, 8.4, 26.28), "steel")
    g.box("stock", "stock_tang", (7.4, 9.9, 13.4), (8.6, 10.15, 16.0), "steel_dark")
    sling_loop(g, "stock", "sling_rear", 9.1, 6.0, 24.0)
    long_gun(g, pivot, sight=[8, 12.85, 1.0], muzzle=[8, 9.0, -15.9], left_hand=[5.7, 9.0, -4.8],
             mounts={"optic": [8, 11.45, 6.0], "muzzle": [8, 9.0, -13.8], "underbarrel": [8, 6.8, -8.0],
                     "stock": [8, 8.8, 13.6]},
             pivots={"action": [8, 10.7, 11.4], "magazine": [8, 6.6, 5.2]}, hip=[0.30, -0.37, -0.55], ads=0.34,
             flash=1.2, eject=[9.7, 7.6, 7.5])
    return g


# ==================================================================================================================
# Voidcaster: experimental singularity projector
# ==================================================================================================================

def voidcaster():
    g = Gun("voidcaster", "energy", scale=0.5)
    # Dark core wrapped in faceted armour plates with light leaking through the seams.
    bevel(g, "body", "core", (6.55, 7.0, -4.0), (9.45, 10.9, 12.0), "void", c=0.7)
    bevel(g, "body", "shell_top", (6.6, 10.4, -5.6), (9.4, 11.8, 10.4), "void_plate", c=0.7, edges="top")
    segment(g, "body", "shell_nose", 11.1, -7.1, 1.9, -22.5, 0.7, 2.0, "void_plate")
    for tag, z0, z1 in (("front", -3.4, 1.8), ("mid", 2.4, 7.4), ("rear", 8.0, 11.7)):
        bevel(g, "body", "plate_" + tag, (6.2, 7.35, z0), (9.8, 8.7, z1), "void_plate", c=0.55, edges="bottom")
        bevel(g, "body", "plate_up_" + tag, (6.2, 9.1, z0), (9.8, 10.5, z1), "void_plate", c=0.55, edges="top")
        sides(overlay, g, "body", "rune_" + tag, 1.8, 9.55, 9.75, z0 + 0.6, z1 - 0.6, "void", h=0.02)
    g.box("body", "seam", (6.42, 8.7, -3.2), (9.58, 9.1, 11.5), "glow_violet")
    for i, z in enumerate((1.8, 7.4)):
        g.box("body", f"seam_v_{i}", (6.44, 7.7, z), (9.56, 10.3, z + 0.6), "glow_violet")
    g.box("body", "seam_top_l", (6.5, 10.72, -5.2), (6.62, 10.92, 9.8), "glow_violet")
    g.box("body", "seam_top_r", (9.38, 10.72, -5.2), (9.5, 10.92, 9.8), "glow_violet")
    # Emitter: focusing barrel with glowing rings, three swept prongs and a lens.
    tube(g, "body", "emitter", 9.0, 0.8, -11.0, -4.0, "void", fine=True)
    tube(g, "body", "emitter_collar", 9.0, 1.25, -5.0, -3.8, "void_plate")
    for i, z in enumerate((-10.1, -8.4, -6.7)):
        ring(g, "body", f"focus_ring_{i}", 9.0, 0.92, z, 0.35, "glow_violet")
        ring(g, "body", f"focus_clamp_{i}", 9.0, 0.98, z + 0.35, 0.3, "void_plate")
    g.box("body", "prong_top", (7.65, 10.45, -11.6), (8.35, 11.05, -4.0), "void_plate")
    segment(g, "body", "prong_top_tip", 10.42, -13.0, 1.7, -22.5, 0.5, 0.6, "void_plate")
    for tag, x0, x1 in (("l", 6.0, 6.55), ("r", 9.45, 10.0)):
        g.box("body", "prong_" + tag, (x0, 7.35, -11.6), (x1, 8.0, -4.0), "void_plate")
        s = -1 if tag == "l" else 1
        g.box("body", "prong_tip_" + tag, (x0 + 0.04, 7.42, -13.0), (x1 - 0.04, 7.93, -11.4), "void_plate", rot=("y", 22.5 * s * -1, (x0 if s < 0 else x1, 7.7, -11.6)))
        bevel(g, "body", "prong_root_" + tag, (x0 - 0.05, 7.05, -4.8), (x1 + 0.05, 8.4, -2.9), "void", c=0.25, edges={"tf", "bf"}, axis="x")
    g.box("body", "prong_glow_top", (7.8, 10.38, -11.4), (8.2, 10.47, -5.2), "glow_violet")
    g.box("body", "prong_glow_l", (6.53, 7.55, -11.4), (6.6, 7.8, -5.0), "glow_violet")
    g.box("body", "prong_glow_r", (9.4, 7.55, -11.4), (9.47, 7.8, -5.0), "glow_violet")
    tube(g, "muzzle", "lens_ring", 9.0, 0.95, -11.2, -10.85, "void_plate")
    lens(g, "muzzle", "lens", 9.0, 0.72, -11.27, "lens_void")
    # Heat vent shutter (action) over a glowing channel.
    g.box("body", "vent_glow", (7.2, 11.75, 2.2), (8.8, 11.87, 7.8), "glow_violet")
    bevel(g, "action", "vent_shutter", (7.0, 11.88, 2.0), (9.0, 12.32, 8.0), "void_plate", c=0.25, edges="top")
    for i in range(5):
        g.box("action", f"vent_slat_{i}", (7.35, 12.3, 2.6 + i * 1.05), (8.65, 12.36, 3.1 + i * 1.05), "glow_violet" if i % 2 == 0 else "recess")
    # Ghost-ring sight with a glowing post (sights).
    g.box("sights", "ring_base", (7.1, 11.75, 9.0), (8.9, 12.15, 10.0), "void_plate")
    for tag, x0, x1 in (("l", 7.0, 7.25), ("r", 8.75, 9.0)):
        g.box("sights", "ring_" + tag, (x0, 12.35, 9.3), (x1, 13.65, 9.7), "void_plate")
    g.box("sights", "ring_top", (7.4, 13.95, 9.3), (8.6, 14.2, 9.7), "void_plate")
    g.box("sights", "ring_shoulder", (7.15, 13.62, 9.31), (7.45, 14.0, 9.69), "void_plate")
    g.box("sights", "ring_shoulder_r", (8.55, 13.62, 9.31), (8.85, 14.0, 9.69), "void_plate")
    g.box("sights", "ring_foot", (7.12, 12.1, 9.31), (7.5, 12.4, 9.69), "void_plate")
    g.box("sights", "ring_foot_r", (8.5, 12.1, 9.31), (8.88, 12.4, 9.69), "void_plate")
    g.box("sights", "post", (7.9, 12.1, 9.4), (8.1, 12.7, 9.6), "void_plate")
    g.box("sights", "post_tip", (7.85, 12.7, 9.35), (8.15, 13.0, 9.65), "glow_violet")
    # Grip, trigger and the energy cell (magazine) with a core window.
    trigger_guard(g, "body", 4.6, 9.2, 4.0, 7.1, "void_plate", width=1.1, thick=0.36)
    trigger(g, "body", 6.3, 7.0, 4.6, "steel")
    pivot = pistol_grip(g, "body", 8.6, 7.0, length=2.8, depth=7.0, width=2.3, mat="void_plate", finger_grooves=False,
                        cap_mat="void", core="void")
    for tag, x0, x1 in (("l", 6.8, 6.86), ("r", 9.14, 9.2)):
        g.box("body", "grip_glow_" + tag, (x0, 2.2, 9.7), (x1, 5.6, 10.0), "glow_violet", rot=("x", GRIP_TILT, (8, 7.0, 10.0)))
    bevel(g, "body", "cell_well", (6.65, 6.1, 0.3), (9.35, 7.3, 4.5), "void_plate", c=0.4, axis="y")
    bevel(g, "magazine", "cell", (7.0, 2.8, 0.8), (9.0, 6.2, 4.0), "void", c=0.4, axis="y")
    sides(overlay, g, "magazine", "cell_window", 1.0, 3.3, 5.7, 1.5, 3.3, "glow_violet", h=0.05)
    sides(overlay, g, "magazine", "cell_bar", 1.05, 4.35, 4.65, 1.3, 3.5, "void_plate", h=0.05)
    bevel(g, "magazine", "cell_cap", (6.8, 2.3, 0.6), (9.2, 2.85, 4.2), "void_plate", c=0.4, axis="y")
    # Heat sink fins and compact stock.
    bevel(g, "body", "heat_sink", (7.1, 7.9, 12.0), (8.9, 10.4, 15.4), "void", c=0.4)
    g.box("body", "heat_sink_glow", (7.0, 8.3, 12.2), (9.0, 10.0, 15.2), "glow_violet", hidden=("north", "south"))
    for i in range(4):
        bevel(g, "body", f"heat_fin_{i}", (6.7, 7.5, 12.35 + i * 0.8), (9.3, 10.8, 12.75 + i * 0.8), "void_plate", c=0.55)
    bevel(g, "stock", "stock", (6.85, 8.0, 15.4), (9.15, 10.5, 20.4), "void_plate", c=0.55, edges="top")
    segment(g, "stock", "stock_strut", 8.6, 15.4, 4.6, 22.5, 0.9, 1.8, "void_plate")
    bevel(g, "stock", "stock_heel", (6.85, 6.4, 18.6), (9.15, 8.4, 20.4), "void_plate", c=0.4, edges={"tl", "tr"}, axis="y")
    sides(overlay, g, "stock", "stock_seam", 1.15, 8.9, 9.15, 15.8, 20.1, "glow_violet", h=0.03)
    butt_pad(g, "stock", 20.4, 6.4, 10.4, width=2.3)
    long_gun(g, pivot, sight=[8, 12.85, 9.5], muzzle=[8, 9.0, -11.4], left_hand=[8, 7.2, -2.6],
             mounts={}, pivots={"action": [8, 11.9, 8.0], "magazine": [8, 6.2, 2.4]}, hip=[0.29, -0.34, -0.55],
             ads=0.25, shell="none", flash=0.9, eject=[9.8, 9.0, 6.0])
    return g


# ==================================================================================================================
# Eclipse Railgun: capacitor-driven electromagnetic rifle with an integrated scope
# ==================================================================================================================

def eclipse_railgun():
    g = Gun("eclipse_railgun", "railgun", scale=0.46)
    # Gunmetal spine under white faceted armour.
    bevel(g, "body", "spine", (6.6, 6.8, -2.0), (9.4, 10.3, 16.0), "gunmetal", c=0.5)
    bevel(g, "body", "armor_top", (6.7, 9.9, -1.2), (9.3, 10.85, 14.4), "white", c=0.6, edges="top")
    for tag, z0, z1 in (("a", -0.8, 0.8), ("b", 9.4, 13.8)):
        bevel(g, "body", "armor_" + tag, (6.4, 7.4, z0), (9.6, 9.8, z1), "white", c=0.5)
    sides(overlay, g, "body", "glow", 1.4, 9.35, 9.6, 1.0, 9.2, "glow_cyan", h=0.05)
    sides(overlay, g, "body", "armor_mark", 1.6, 8.0, 8.25, 10.2, 13.2, "accent", h=0.02)
    # Twin rails with glowing inner faces, tied by insulating braces.
    bevel(g, "body", "rail_top", (6.8, 9.6, -15.6), (9.2, 10.7, -2.0), "steel_dark", c=0.4, edges="top")
    bevel(g, "body", "rail_bottom", (6.8, 6.4, -15.4), (9.2, 7.4, -2.0), "steel_dark", c=0.4, edges="bottom")
    g.box("body", "core_top", (7.3, 9.4, -15.0), (8.7, 9.62, -2.0), "glow_cyan")
    g.box("body", "core_bottom", (7.3, 7.38, -15.0), (8.7, 7.6, -2.0), "glow_cyan")
    bevel(g, "body", "rail_fin_top", (7.5, 10.6, -14.6), (8.5, 11.15, -3.0), "white", c=0.3, edges="top")
    for i, z in enumerate((-14.0, -10.7, -7.4, -4.1)):
        for s, tag in ((-1, "l"), (1, "r")):
            x0, x1 = sorted((8 + s * 1.1, 8 + s * 1.55))
            bevel(g, "body", f"brace_{tag}_{i}", (x0, 6.1, z), (x1, 10.95, z + 1.0), "white", c=0.35, edges={"tf", "tk", "bf", "bk"}, axis="x")
            overlay(g, "body", f"brace_glow_{tag}_{i}", 8 + s * 1.55, 7.9, 9.1, z + 0.35, z + 0.65, "glow_cyan", h=0.03)
            overlay(g, "body", f"brace_bolt_{tag}_{i}", 8 + s * 1.55, 9.9, 10.3, z + 0.3, z + 0.7, "steel_dark", h=0.03)
    bevel(g, "muzzle", "muzzle_cap_top", (6.6, 9.35, -15.9), (9.4, 10.95, -15.2), "white", c=0.45, edges="top")
    bevel(g, "muzzle", "muzzle_cap_bottom", (6.6, 6.15, -15.9), (9.4, 7.65, -15.2), "white", c=0.45, edges="bottom")
    g.box("muzzle", "muzzle_glow_top", (7.4, 9.5, -15.93), (8.6, 9.7, -15.88), "glow_cyan")
    g.box("muzzle", "muzzle_glow_bottom", (7.4, 7.3, -15.93), (8.6, 7.5, -15.88), "glow_cyan")
    # Charging collar (action) that slides forward as the capacitors charge.
    bevel(g, "action", "collar", (6.25, 5.95, -2.8), (9.75, 11.1, -1.4), "white", c=0.9)
    bevel(g, "action", "collar_band", (6.2, 5.9, -2.3), (9.8, 11.15, -1.9), "steel_dark", c=0.9)
    sides(overlay, g, "action", "collar_glow", 1.8, 7.9, 9.1, -2.25, -1.95, "glow_cyan", h=0.03)
    # Capacitor banks on both flanks.
    for side, cx in (("l", 5.6), ("r", 10.4)):
        tube(g, "body", f"cap_{side}", 8.4, 0.68, 1.0, 9.0, "white", cx=cx, fine=True)
        for i, z in enumerate((2.4, 4.6, 6.8)):
            ring(g, "body", f"cap_{side}_band_{i}", 8.4, 0.74, z, 0.35, "glow_cyan", cx=cx)
        tube(g, "body", f"cap_{side}_front", 8.4, 0.76, 0.6, 1.3, "steel_dark", cx=cx)
        tube(g, "body", f"cap_{side}_back", 8.4, 0.76, 8.7, 9.4, "steel_dark", cx=cx)
        for i, z in enumerate((1.5, 7.8)):
            g.box("body", f"cap_{side}_bracket_{i}", (min(cx, 8.0), 8.1, z), (max(cx, 8.0), 8.7, z + 0.5), "gunmetal")
    # Integrated scope (sights).
    for i, z in enumerate((2.0, 9.0)):
        g.box("sights", f"scope_mount_{i}", (7.4, 10.7, z), (8.6, 11.6, z + 1.0), "anodized")
        tube(g, "sights", f"scope_ring_{i}", 12.2, 1.0, z, z + 1.0, "anodized")
    tube(g, "sights", "scope_tube", 12.2, 0.8, 0.6, 11.0, "anodized", fine=True)
    tube(g, "sights", "scope_objective", 12.2, 1.15, -1.6, 0.6, "anodized", fine=True)
    tube(g, "sights", "scope_objective_lip", 12.2, 1.2, -1.68, -1.3, "white")
    tube(g, "sights", "scope_ocular", 12.2, 1.05, 11.0, 13.2, "anodized", fine=True)
    tube(g, "sights", "scope_eyecup", 12.2, 1.1, 12.7, 13.25, "rubber")
    lens(g, "sights", "scope_lens_front", 12.2, 0.98, -1.76, "lens_glow")
    lens(g, "sights", "scope_lens_rear", 12.2, 0.84, 13.3, "lens", rear=True)
    bevel(g, "sights", "turret_top", (7.4, 12.9, 5.2), (8.6, 13.7, 6.4), "white", c=0.35, axis="y")
    knob(g, "sights", "turret_side", 8.8, 9.5, 12.2, 5.8, 0.6, "white", cap="pin_dark")
    g.box("sights", "turret_glow", (7.7, 13.68, 5.5), (8.3, 13.76, 6.1), "glow_cyan")
    # Grip, energy cell (magazine), forward grip and stock.
    trigger_guard(g, "body", 5.8, 10.2, 4.0, 6.9, "gunmetal", width=1.1, thick=0.38)
    trigger(g, "body", 7.5, 6.8, 4.6, "steel")
    pivot = pistol_grip(g, "body", 9.6, 6.8, length=2.9, depth=7.0, width=2.3, mat="grip", cap_mat="white")
    bevel(g, "magazine", "cell", (6.9, 3.2, 11.6), (9.1, 6.8, 15.2), "white", c=0.4, axis="y")
    sides(overlay, g, "magazine", "cell_window", 1.1, 3.8, 6.2, 12.3, 14.5, "glow_cyan", h=0.09)
    for i in range(2):
        sides(overlay, g, "magazine", f"cell_bar_{i}", 1.19, 4.45 + i * 0.8, 4.65 + i * 0.8, 12.2, 14.6, "gunmetal", h=0.03)
    bevel(g, "magazine", "cell_cap", (6.8, 2.7, 11.4), (9.2, 3.25, 15.4), "gunmetal", c=0.4, axis="y")
    bevel(g, "body", "fore_grip", (7.05, 3.4, -6.1), (8.95, 6.5, -3.9), "polymer", c=0.4, axis="y")
    g.box("body", "fore_grip_panel", (6.98, 3.9, -5.6), (9.02, 6.0, -4.4), "grip")
    bevel(g, "body", "fore_grip_cap", (6.9, 3.0, -6.25), (9.1, 3.45, -3.75), "white", c=0.45, axis="y")
    bevel(g, "body", "stock", (6.7, 7.9, 16.0), (9.3, 10.3, 22.4), "white", c=0.55)
    segment(g, "body", "stock_strut", 8.6, 15.6, 5.6, 22.5, 1.0, 2.2, "white")
    bevel(g, "body", "stock_heel", (6.7, 5.2, 20.0), (9.3, 8.4, 22.4), "white", c=0.5, edges={"tl", "tr"}, axis="y")
    g.box("body", "stock_vent_l", (6.64, 8.6, 17.0), (6.72, 9.7, 21.6), "white_vent")
    g.box("body", "stock_vent_r", (9.28, 8.6, 17.0), (9.36, 9.7, 21.6), "white_vent")
    bevel(g, "body", "cheek", (6.95, 10.2, 16.4), (9.05, 10.85, 21.6), "polymer", c=0.35, edges="top")
    butt_pad(g, "body", 22.4, 5.2, 10.8, width=2.5)
    long_gun(g, pivot, sight=[8, 12.2, 13.2], muzzle=[8, 8.5, -16.0], left_hand=[8, 4.9, -5.0],
             mounts={}, pivots={"action": [8, 8.5, -2.1], "magazine": [8, 6.8, 13.4]}, hip=[0.30, -0.36, -0.55],
             ads=0.22, shell="none", flash=1.6, eject=[9.8, 9.0, 6.0])
    return g


ALL = [r9_sidearm, ironfang_50, warden_357, viper_9, spectre_pdw, arx_16, raven_ak, mantis_br, breacher_12, thunderpump,
       ghostline_m24, longshot_50, titan_56, bulwark_762, voidcaster, eclipse_railgun]
