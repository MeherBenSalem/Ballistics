package com.nightbeam.remnants.ballistics.config;

import net.minecraftforge.common.ForgeConfigSpec;

/**
 * Per-player presentation settings ({@code config/remnants_ballistics-client.toml}). Lives in the common package so
 * the spec can be referenced from the client entry point, but is only registered on the physical client.
 */
public final class ClientConfig {
    public static final ForgeConfigSpec SPEC;

    // HUD
    public static final ForgeConfigSpec.BooleanValue HUD_ENABLED;
    public static final ForgeConfigSpec.EnumValue<HudAnchor> HUD_ANCHOR;
    public static final ForgeConfigSpec.IntValue HUD_OFFSET_X;
    public static final ForgeConfigSpec.IntValue HUD_OFFSET_Y;
    public static final ForgeConfigSpec.DoubleValue HUD_SCALE;
    public static final ForgeConfigSpec.DoubleValue HUD_OPACITY;
    public static final ForgeConfigSpec.BooleanValue DYNAMIC_CROSSHAIR;
    public static final ForgeConfigSpec.IntValue CROSSHAIR_COLOR;
    public static final ForgeConfigSpec.BooleanValue HITMARKERS;
    public static final ForgeConfigSpec.BooleanValue HIGH_CONTRAST;
    public static final ForgeConfigSpec.BooleanValue RELOAD_TEXT;
    // Controls
    public static final ForgeConfigSpec.BooleanValue TOGGLE_AIM;
    public static final ForgeConfigSpec.DoubleValue AIM_SENSITIVITY;
    public static final ForgeConfigSpec.BooleanValue SCALE_SENSITIVITY_WITH_ZOOM;
    // Visuals
    public static final ForgeConfigSpec.DoubleValue WEAPON_BOB;
    public static final ForgeConfigSpec.DoubleValue WEAPON_SWAY;
    public static final ForgeConfigSpec.DoubleValue CAMERA_SHAKE;
    public static final ForgeConfigSpec.DoubleValue CAMERA_MOTION;
    public static final ForgeConfigSpec.BooleanValue MUZZLE_FLASH;
    public static final ForgeConfigSpec.DoubleValue FLASH_BRIGHTNESS;
    public static final ForgeConfigSpec.BooleanValue TRACERS;
    public static final ForgeConfigSpec.BooleanValue SHELL_EJECTION;
    public static final ForgeConfigSpec.IntValue MAX_BULLET_HOLES;
    public static final ForgeConfigSpec.DoubleValue PARTICLE_INTENSITY;
    public static final ForgeConfigSpec.DoubleValue VIEWMODEL_FOV_OFFSET_X;
    public static final ForgeConfigSpec.DoubleValue VIEWMODEL_FOV_OFFSET_Y;
    public static final ForgeConfigSpec.DoubleValue VIEWMODEL_OFFSET_Z;
    // Audio
    public static final ForgeConfigSpec.DoubleValue GUNSHOT_VOLUME;
    public static final ForgeConfigSpec.DoubleValue MECHANICAL_VOLUME;
    public static final ForgeConfigSpec.DoubleValue HITMARKER_VOLUME;

    static {
        ForgeConfigSpec.Builder b = new ForgeConfigSpec.Builder();
        b.comment("Weapon HUD").push("hud");
        HUD_ENABLED = b.define("enabled", true);
        HUD_ANCHOR = b.comment("Screen corner the ammo panel is anchored to").defineEnum("anchor", HudAnchor.BOTTOM_RIGHT);
        HUD_OFFSET_X = b.comment("Horizontal offset from the anchor in GUI pixels").defineInRange("offsetX", 8, -2000, 2000);
        HUD_OFFSET_Y = b.comment("Vertical offset from the anchor in GUI pixels").defineInRange("offsetY", 8, -2000, 2000);
        HUD_SCALE = b.defineInRange("scale", 1.0, 0.5, 3.0);
        HUD_OPACITY = b.defineInRange("opacity", 0.85, 0.1, 1.0);
        DYNAMIC_CROSSHAIR = b.comment("Replace the vanilla crosshair with a spread-aware crosshair while holding a weapon").define("dynamicCrosshair", true);
        CROSSHAIR_COLOR = b.comment("Crosshair colour as 0xRRGGBB").defineInRange("crosshairColor", 0xFFFFFF, 0, 0xFFFFFF);
        HITMARKERS = b.define("hitmarkers", true);
        HIGH_CONTRAST = b.comment("Draw HUD text and crosshair with dark outlines for readability").define("highContrast", false);
        RELOAD_TEXT = b.comment("Show a 'RELOADING' label in addition to the progress bar").define("reloadText", true);
        b.pop();

        b.comment("Controls").push("controls");
        TOGGLE_AIM = b.comment("Aim is toggled by a click instead of held").define("toggleAim", false);
        AIM_SENSITIVITY = b.comment("Mouse sensitivity multiplier while aiming").defineInRange("aimSensitivity", 0.85, 0.05, 2.0);
        SCALE_SENSITIVITY_WITH_ZOOM = b.comment("Additionally divide sensitivity by optic magnification").define("scaleSensitivityWithZoom", true);
        b.pop();

        b.comment("Visual effects. Reduce these for accessibility or performance.").push("visuals");
        WEAPON_BOB = b.defineInRange("weaponBob", 1.0, 0.0, 2.0);
        WEAPON_SWAY = b.defineInRange("weaponSway", 1.0, 0.0, 2.0);
        CAMERA_SHAKE = b.comment("Camera shake from firing (0 disables; does not change recoil itself)").defineInRange("cameraShake", 1.0, 0.0, 2.0);
        CAMERA_MOTION = b.comment("Smooth camera movement when firing and reloading: a short nod per shot and a dip and tilt while reloading (0 disables; purely visual, never moves your aim)").defineInRange("cameraMotion", 1.0, 0.0, 2.0);
        MUZZLE_FLASH = b.define("muzzleFlash", true);
        FLASH_BRIGHTNESS = b.comment("Muzzle flash brightness (lower for photosensitivity)").defineInRange("flashBrightness", 1.0, 0.0, 1.0);
        TRACERS = b.define("tracers", true);
        SHELL_EJECTION = b.define("shellEjection", true);
        MAX_BULLET_HOLES = b.defineInRange("maxBulletHoles", 256, 0, 4096);
        PARTICLE_INTENSITY = b.comment("Scales impact particle counts (0 disables)").defineInRange("particleIntensity", 1.0, 0.0, 2.0);
        VIEWMODEL_FOV_OFFSET_X = b.comment("Viewmodel horizontal offset").defineInRange("viewmodelOffsetX", 0.0, -0.5, 0.5);
        VIEWMODEL_FOV_OFFSET_Y = b.comment("Viewmodel vertical offset").defineInRange("viewmodelOffsetY", 0.0, -0.5, 0.5);
        VIEWMODEL_OFFSET_Z = b.comment("Viewmodel depth offset").defineInRange("viewmodelOffsetZ", 0.0, -0.5, 0.5);
        b.pop();

        b.comment("Audio").push("audio");
        GUNSHOT_VOLUME = b.defineInRange("gunshotVolume", 1.0, 0.0, 2.0);
        MECHANICAL_VOLUME = b.comment("Reloads, bolts, pumps, casings").defineInRange("mechanicalVolume", 1.0, 0.0, 2.0);
        HITMARKER_VOLUME = b.defineInRange("hitmarkerVolume", 0.7, 0.0, 2.0);
        b.pop();
        SPEC = b.build();
    }

    private ClientConfig() {}

    public static double get(ForgeConfigSpec.DoubleValue value) {
        return SPEC.isLoaded() ? value.get() : value.getDefault();
    }

    public static int get(ForgeConfigSpec.IntValue value) {
        return SPEC.isLoaded() ? value.get() : value.getDefault();
    }

    public static boolean get(ForgeConfigSpec.BooleanValue value) {
        return SPEC.isLoaded() ? value.get() : value.getDefault();
    }

    public static <E extends Enum<E>> E get(ForgeConfigSpec.EnumValue<E> value) {
        return SPEC.isLoaded() ? value.get() : value.getDefault();
    }

    public enum HudAnchor {
        BOTTOM_RIGHT, BOTTOM_LEFT, TOP_RIGHT, TOP_LEFT
    }
}
