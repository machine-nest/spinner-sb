# spinner-sb

LinuxCNC retrofit of a Spinner SB-CNC lathe (original manual: `doc/sb_810t_1992_06_26.pdf`).

- [`config/spinner-sb/`](config/spinner-sb/) — machine config (INI/HAL/tool table)
- [`doc/`](doc/) — original manuals, kinematics and retrofit plan
- [`tools/`](tools/) — helper scripts

## Hardware

- Mesa 7i80DB (ethernet) + 7i77 (analog out, encoders, isolated I/O)
- Analog 0-10V drives (X, Z, spindle), quadrature encoder feedback
- TBD: motors, screws, spindle encoder
