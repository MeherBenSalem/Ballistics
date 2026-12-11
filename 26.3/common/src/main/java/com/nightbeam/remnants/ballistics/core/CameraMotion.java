package com.nightbeam.remnants.ballistics.core;

import com.nightbeam.remnants.ballistics.combat.ReloadPhase;

/**
 * Smooth, purely visual camera movement for firing and reloading (the Discord "camera movement" suggestion).
 * <p>
 * It never changes where the player aims: the offsets are added to the rendered camera only, on top of the
 * existing recoil and shake. Firing gives a short upward nod and tilt that springs back; reloading dips and tilts
 * the view towards the weapon, with small nudges when the magazine seats and the action closes, and eases back
 * when the reload ends or is cancelled.
 * <p>
 * Pure Java so it can be unit tested; the client steps it every frame and reads {@link #pitch()} and {@link #roll()}.
 * Positive pitch looks down, positive roll tilts the view clockwise.
 */
public final class CameraMotion {
    /** Strongest reload dip and tilt, in degrees, at scale 1. */
    static final float RELOAD_PITCH = 2.4f;
    static final float RELOAD_ROLL = -2.2f;
    /** Nudge when the magazine seats or a round goes in, in degrees. */
    static final float SEAT_NUDGE = 1.1f;
    /** Highest total offset this class ever adds, in degrees, at scale 2. */
    public static final float MAX_ANGLE = 12f;

    private static final float SHOT_STIFFNESS = 140f;
    private static final float SHOT_DAMPING = 2f * (float) Math.sqrt(SHOT_STIFFNESS);
    private static final float RELOAD_FOLLOW = 10f;

    // Firing spring (degrees and degrees per second)
    private float shotPitch;
    private float shotPitchVelocity;
    private float shotRoll;
    private float shotRollVelocity;
    private boolean rollRight;

    // Reload pose
    private ReloadPhase phase;
    private float phaseSeconds;
    private float phaseElapsed;
    private boolean empty;
    private float reloadPitch;
    private float reloadRoll;

    /**
     * A shot was fired.
     *
     * @param kick        the weapon's visual kick stat (about 0.7 to 1 for pistols and rifles, 3 to 4.5 for shotguns and snipers)
     * @param adsProgress 0 = hip fire, 1 = aimed; aiming keeps the view steadier
     */
    public void onShot(float kick, float adsProgress) {
        float strength = clamp(kick, 0f, 5f) * (1f - 0.5f * clamp(adsProgress, 0f, 1f));
        // An upward nod (negative pitch) that springs back, and a small tilt that alternates sides.
        shotPitchVelocity -= 28f * strength;
        shotRollVelocity += (rollRight ? 16f : -16f) * strength;
        rollRight = !rollRight;
    }

    /** A reload phase started (predicted or confirmed by the server). {@code DONE} and {@code CANCEL} end it. */
    public void onReloadPhase(ReloadPhase newPhase, float seconds, boolean emptyReload) {
        if (newPhase == ReloadPhase.DONE || newPhase == ReloadPhase.CANCEL) {
            phase = null;
            return;
        }
        phase = newPhase;
        phaseSeconds = Math.max(0.05f, seconds);
        phaseElapsed = 0f;
        empty = emptyReload;
    }

    /** The held weapon changed or the player left the world: drop everything at once. */
    public void reset() {
        shotPitch = shotPitchVelocity = shotRoll = shotRollVelocity = 0f;
        reloadPitch = reloadRoll = 0f;
        phase = null;
    }

    /** Advances by {@code dt} seconds of render time. */
    public void step(float dt) {
        if (dt <= 0f) return;
        dt = Math.min(dt, 0.1f);
        // Critically damped springs: they settle without bouncing past rest.
        shotPitchVelocity += (-SHOT_STIFFNESS * shotPitch - SHOT_DAMPING * shotPitchVelocity) * dt;
        shotPitch += shotPitchVelocity * dt;
        shotRollVelocity += (-SHOT_STIFFNESS * shotRoll - SHOT_DAMPING * shotRollVelocity) * dt;
        shotRoll += shotRollVelocity * dt;

        float targetPitch = 0f;
        float targetRoll = 0f;
        if (phase != null) {
            phaseElapsed += dt;
            float p = Math.min(1f, phaseElapsed / phaseSeconds);
            float hold = reloadHold(phase, p, empty);
            targetPitch = RELOAD_PITCH * hold + SEAT_NUDGE * reloadNudge(phase, p, empty);
            targetRoll = RELOAD_ROLL * hold;
        }
        // Follow the reload pose smoothly, so starting, cancelling and finishing all ease instead of snapping.
        float follow = 1f - (float) Math.exp(-RELOAD_FOLLOW * dt);
        reloadPitch += (targetPitch - reloadPitch) * follow;
        reloadRoll += (targetRoll - reloadRoll) * follow;
    }

    /** Camera pitch to add this frame, in degrees, for the given strength setting (0 disables, 1 default, 2 max). */
    public float pitch(float scale) {
        return clamp((shotPitch + reloadPitch) * clamp(scale, 0f, 2f), -MAX_ANGLE, MAX_ANGLE);
    }

    /** Camera roll to add this frame, in degrees, for the given strength setting. */
    public float roll(float scale) {
        return clamp((shotRoll + reloadRoll) * clamp(scale, 0f, 2f), -MAX_ANGLE, MAX_ANGLE);
    }

    public boolean isReloading() {
        return phase != null;
    }

    /**
     * How far into the reload pose the camera is (0 = normal view, 1 = fully dipped) at progress {@code p} of a phase.
     * A magazine swap dips in, holds and comes back up before the end; a single-load reload dips on START, stays
     * down for each INSERT and comes back up on END.
     */
    static float reloadHold(ReloadPhase phase, float p, boolean empty) {
        return switch (phase) {
            case MAGAZINE -> {
                float out = empty ? 0.88f : 0.8f;
                yield smoothstep(0f, 0.2f, p) * (1f - smoothstep(out, 1f, p));
            }
            case START -> smoothstep(0f, 1f, p);
            case INSERT -> 1f;
            case END -> 1f - smoothstep(0.3f, 1f, p);
            default -> 0f;
        };
    }

    /** Short nudges (0 to 1) for the moments a reload "lands": the magazine seating, a round going in, the bolt closing. */
    static float reloadNudge(ReloadPhase phase, float p, boolean empty) {
        return switch (phase) {
            case MAGAZINE -> bump(p, 0.6f, 0.07f) + (empty ? 0.7f * bump(p, 0.8f, 0.05f) : 0f);
            case INSERT -> 0.5f * bump(p, 0.55f, 0.15f);
            case END -> 0.8f * bump(p, 0.2f, 0.12f);
            default -> 0f;
        };
    }

    /** Smooth 0..1 rise between {@code edge0} and {@code edge1}. */
    static float smoothstep(float edge0, float edge1, float x) {
        float t = clamp((x - edge0) / (edge1 - edge0), 0f, 1f);
        return t * t * (3f - 2f * t);
    }

    /** A smooth bump that peaks at 1 at {@code centre} and is 0 more than {@code width} away from it. */
    static float bump(float x, float centre, float width) {
        float d = Math.abs(x - centre) / width;
        if (d >= 1f) return 0f;
        float c = (float) Math.cos(d * Math.PI * 0.5);
        return c * c;
    }

    private static float clamp(float v, float lo, float hi) {
        return v < lo ? lo : (v > hi ? hi : v);
    }
}
