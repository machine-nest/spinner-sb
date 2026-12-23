#!/usr/bin/env python3
"""Automatic grease impulse: [LUBE]PULSE seconds every [LUBE]DISTANCE mm of combined X + Z travel.

Pins (component "lube"):
  x-pos, z-pos   in   joint position feedback (mm); travel = sum of |change| of both axes
  enable         in   machine enabled; a due impulse waits until true
  pulse          out  true for PULSE seconds
  distance       out  travel since the last impulse, m
Travel since the last impulse is kept in lube.state (next to this script), so it survives restarts.
Position jumps above JUMP mm between two samples (homing sets the offset) are not counted.
"""
import json, os, signal, sys, time
import hal

DIR = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(DIR, "lube.state")
PERIOD = 0.02  # s
JUMP = 20.0    # mm per sample


def ini_float(section, name, default):
    try:
        import linuxcnc
        v = linuxcnc.ini(os.environ["INI_FILE_NAME"]).find(section, name)
        return float(v) if v else default
    except Exception:
        return default


def load():
    try:
        with open(STATE) as f:
            return float(json.load(f).get("acc", 0.0))
    except (OSError, ValueError):
        return 0.0


def save(acc):
    tmp = STATE + ".tmp"
    with open(tmp, "w") as f:
        json.dump({"acc": acc}, f)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, STATE)


def main():
    signal.signal(signal.SIGTERM, lambda *a: sys.exit(0))
    dist = ini_float("LUBE", "DISTANCE", 40000.0)
    width = ini_float("LUBE", "PULSE", 0.5)
    h = hal.component("lube")
    xp = h.newpin("x-pos", hal.HAL_FLOAT, hal.HAL_IN)
    zp = h.newpin("z-pos", hal.HAL_FLOAT, hal.HAL_IN)
    en = h.newpin("enable", hal.HAL_BIT, hal.HAL_IN)
    pulse = h.newpin("pulse", hal.HAL_BIT, hal.HAL_OUT)
    dpin = h.newpin("distance", hal.HAL_FLOAT, hal.HAL_OUT)
    acc = load()
    h.ready()
    last = None
    pulse_end = 0.0
    saved_acc, saved_t = acc, time.time()
    try:
        while True:
            time.sleep(PERIOD)
            now = time.time()
            cur = (xp.get(), zp.get())
            if last is not None:
                dx, dz = abs(cur[0] - last[0]), abs(cur[1] - last[1])
                if dx < JUMP and dz < JUMP:
                    acc += dx + dz
            last = cur
            if pulse.get() and now >= pulse_end:
                pulse.set(False)
                save(acc)
                saved_acc, saved_t = acc, now
            elif not pulse.get() and acc >= dist and en.get():
                pulse.set(True)
                pulse_end = now + width
                acc -= dist
            dpin.set(acc / 1000.0)
            if acc != saved_acc and now - saved_t > 5:
                save(acc)
                saved_acc, saved_t = acc, now
    finally:
        save(acc)


if __name__ == "__main__":
    main()
