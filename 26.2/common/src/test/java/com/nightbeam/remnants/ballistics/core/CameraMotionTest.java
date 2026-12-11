package com.nightbeam.remnants.ballistics.core;

import com.nightbeam.remnants.ballistics.combat.ReloadPhase;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class CameraMotionTest {
    private static final float FRAME = 1f / 60f;

    private static void run(CameraMotion m, float seconds) {
        for (float t = 0f; t < seconds; t += FRAME) m.step(FRAME);
    }

    @Test
    void restingCameraDoesNotMove() {
        CameraMotion m = new CameraMotion();
        run(m, 1f);
        assertEquals(0f, m.pitch(1f), 1e-6);
        assertEquals(0f, m.roll(1f), 1e-6);
    }

    @Test
    void aShotNodsUpThenSettlesWithoutOvershoot() {
        CameraMotion m = new CameraMotion();
        m.onShot(1f, 0f);
        float peak = 0f;
        float maxAfter = -1f;
        for (int i = 0; i < 60; i++) {
            m.step(FRAME);
            peak = Math.min(peak, m.pitch(1f));
            if (i > 6) maxAfter = Math.max(maxAfter, m.pitch(1f));
        }
        assertTrue(peak < -0.4f, "the view nods up visibly: " + peak);
        assertTrue(peak > -4f, "the nod stays small: " + peak);
        assertTrue(maxAfter <= 0.01f, "critically damped, so it never dips past rest: " + maxAfter);
        assertEquals(0f, m.pitch(1f), 0.05f);
        run(m, 1f);
        assertEquals(0f, m.roll(1f), 0.01f);
    }

    @Test
    void shotTiltAlternatesSides() {
        CameraMotion a = new CameraMotion();
        a.onShot(1f, 0f);
        run(a, 0.05f);
        float first = a.roll(1f);
        run(a, 1f);
        a.onShot(1f, 0f);
        run(a, 0.05f);
        assertTrue(first * a.roll(1f) < 0f);
    }

    @Test
    void aimingAndTheSettingSoftenTheMotionAndZeroDisablesIt() {
        CameraMotion hip = new CameraMotion();
        CameraMotion aimed = new CameraMotion();
        hip.onShot(1f, 0f);
        aimed.onShot(1f, 1f);
        run(hip, 0.05f);
        run(aimed, 0.05f);
        assertTrue(Math.abs(aimed.pitch(1f)) < Math.abs(hip.pitch(1f)));
        assertEquals(0f, hip.pitch(0f), 1e-6);
        assertEquals(0f, hip.roll(0f), 1e-6);
        assertEquals(2f * hip.pitch(1f), hip.pitch(2f), 1e-5);
    }

    @Test
    void magazineReloadDipsTiltsAndComesBackByTheEnd() {
        CameraMotion m = new CameraMotion();
        m.onReloadPhase(ReloadPhase.MAGAZINE, 2f, false);
        run(m, 1f);
        assertTrue(m.pitch(1f) > 1.5f, "dips towards the weapon mid-reload: " + m.pitch(1f));
        assertTrue(m.roll(1f) < -1f, "tilts mid-reload: " + m.roll(1f));
        run(m, 1.3f);
        m.onReloadPhase(ReloadPhase.DONE, 0f, false);
        run(m, 0.6f);
        assertEquals(0f, m.pitch(1f), 0.05f);
        assertEquals(0f, m.roll(1f), 0.05f);
    }

    @Test
    void cancellingAReloadEasesBackInsteadOfSnapping() {
        CameraMotion m = new CameraMotion();
        m.onReloadPhase(ReloadPhase.MAGAZINE, 2f, true);
        run(m, 0.8f);
        float before = m.pitch(1f);
        m.onReloadPhase(ReloadPhase.CANCEL, 0f, false);
        m.step(FRAME);
        float after = m.pitch(1f);
        assertTrue(after > before * 0.7f, "one frame later it has not snapped back: " + before + " -> " + after);
        run(m, 1f);
        assertEquals(0f, m.pitch(1f), 0.02f);
        assertFalse(m.isReloading());
    }

    @Test
    void singleLoadReloadStaysDownBetweenRounds() {
        CameraMotion m = new CameraMotion();
        m.onReloadPhase(ReloadPhase.START, 0.5f, true);
        run(m, 0.6f);
        for (int i = 0; i < 4; i++) {
            m.onReloadPhase(ReloadPhase.INSERT, 0.4f, true);
            run(m, 0.4f);
            assertTrue(m.pitch(1f) > 1.5f, "still dipped after round " + i + ": " + m.pitch(1f));
        }
        m.onReloadPhase(ReloadPhase.END, 0.5f, true);
        run(m, 0.6f);
        m.onReloadPhase(ReloadPhase.DONE, 0f, true);
        run(m, 0.6f);
        assertEquals(0f, m.pitch(1f), 0.05f);
    }

    @Test
    void poseCurvesStartAndEndAtRest() {
        for (boolean empty : new boolean[] {false, true}) {
            assertEquals(0f, CameraMotion.reloadHold(ReloadPhase.MAGAZINE, 0f, empty), 1e-6);
            assertEquals(0f, CameraMotion.reloadHold(ReloadPhase.MAGAZINE, 1f, empty), 1e-6);
            assertEquals(1f, CameraMotion.reloadHold(ReloadPhase.MAGAZINE, 0.5f, empty), 1e-6);
            assertEquals(0f, CameraMotion.reloadNudge(ReloadPhase.MAGAZINE, 0f, empty), 1e-6);
            assertEquals(0f, CameraMotion.reloadNudge(ReloadPhase.MAGAZINE, 1f, empty), 1e-6);
        }
        assertEquals(1f, CameraMotion.reloadNudge(ReloadPhase.MAGAZINE, 0.6f, false), 1e-6);
        assertEquals(0f, CameraMotion.reloadHold(ReloadPhase.END, 1f, false), 1e-6);
    }

    @Test
    void offsetsStayWithinTheCapEvenUnderSustainedHeavyFire() {
        CameraMotion m = new CameraMotion();
        m.onReloadPhase(ReloadPhase.MAGAZINE, 3f, true);
        for (int i = 0; i < 200; i++) {
            m.onShot(5f, 0f);
            m.step(FRAME);
            assertTrue(Math.abs(m.pitch(2f)) <= CameraMotion.MAX_ANGLE);
            assertTrue(Math.abs(m.roll(2f)) <= CameraMotion.MAX_ANGLE);
        }
    }

    @Test
    void resetDropsEverything() {
        CameraMotion m = new CameraMotion();
        m.onShot(2f, 0f);
        m.onReloadPhase(ReloadPhase.MAGAZINE, 2f, false);
        run(m, 0.5f);
        m.reset();
        assertEquals(0f, m.pitch(1f), 1e-6);
        assertEquals(0f, m.roll(1f), 1e-6);
        assertFalse(m.isReloading());
    }
}
