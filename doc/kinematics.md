# Kinematics

TBD: X/Z screw pitch, gearing, encoder/step counts, travel, X diameter vs radius.

## Spindle motor (nameplate photo in `doc/`)

Siemens 1FT5076-0AK01-0 permanent-magnet servo, tacho 1FU1050-6AK (6.7 V per 1000 rpm).

| Item | Value |
|---|---|
| Max speed | 6000 rpm |
| Torque M0 (60 K / 100 K) | 18.0 / 22.0 Nm |
| Rated torque Mn (S3 60 %) | 15.0 Nm |
| I0 (60 K / 100 K) | 85.7 / 104.8 A |
| Un | 152 V (Y) |
| Mounting | IM B5, IP64, PTC thermistor |

- The schematic labels the spindle motor 16 Nm / 60 A; the nameplate is authoritative.
- Spindle encoder: AMI Elektronik 100/3, 5 V (TTL level), Fab. Nr. 26222, 1024 PPR, so 4096 counts/rev. At 6000 rpm that is 410 kcount/s,
  well under the 7i77's 2 MHz limit (limit reached at about 29,000 rpm).
- TBD: motor-to-spindle ratio, drive setpoint scaling (assumed +10 V = 6000 rpm), encoder mounting
  (spindle or motor shaft; ratio changes the scale), single-ended or differential outputs
  and supply voltage.
