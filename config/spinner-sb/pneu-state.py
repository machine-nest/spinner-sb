#!/usr/bin/env python3
"""Remember the collet/tailstock latch states across LinuxCNC restarts (see io.hal).

Pins (component "pneu"):
  collet-fb, tailstock-fb   in   current latch state (clamped / forward)
  collet-restore, tailstock-restore   out   held high at startup until the latch confirms the saved state
  ready                     out   true once restored: until then the solenoid outputs stay off
State file: pneumatics.state next to this script, rewritten on every change (never at startup).
"""
import json, os, signal, sys, time
import hal

STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pneumatics.state")
RESTORE_TIMEOUT = 60  # s; give up (outputs enabled anyway, latches stay at default) if the latches never confirm


def load():
    try:
        with open(STATE) as f:
            d = json.load(f)
        return bool(d.get("collet")), bool(d.get("tailstock"))
    except (OSError, ValueError):
        return False, False  # no/invalid file: unclamped, retracted


def save(collet, tailstock):
    tmp = STATE + ".tmp"
    with open(tmp, "w") as f:
        json.dump({"collet": collet, "tailstock": tailstock}, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, STATE)


def main():
    signal.signal(signal.SIGTERM, lambda *a: sys.exit(0))
    h = hal.component("pneu")
    c_fb = h.newpin("collet-fb", hal.HAL_BIT, hal.HAL_IN)
    t_fb = h.newpin("tailstock-fb", hal.HAL_BIT, hal.HAL_IN)
    c_rs = h.newpin("collet-restore", hal.HAL_BIT, hal.HAL_OUT)
    t_rs = h.newpin("tailstock-restore", hal.HAL_BIT, hal.HAL_OUT)
    ready = h.newpin("ready", hal.HAL_BIT, hal.HAL_OUT)
    want_c, want_t = load()
    c_rs.set(want_c)
    t_rs.set(want_t)
    h.ready()
    try:
        t0 = time.time()
        while (bool(c_fb.get()) != want_c or bool(t_fb.get()) != want_t) and time.time() - t0 < RESTORE_TIMEOUT:
            time.sleep(0.05)
        time.sleep(0.2)  # let the latches settle before dropping the restore pulse
        c_rs.set(False)
        t_rs.set(False)
        time.sleep(0.2)
        ready.set(True)
        last = (bool(c_fb.get()), bool(t_fb.get()))
        while True:
            time.sleep(0.1)
            now = (bool(c_fb.get()), bool(t_fb.get()))
            if now != last:
                save(*now)
                last = now
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
