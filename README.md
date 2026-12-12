# spinner-sb

LinuxCNC retrofit of a Spinner SB-CNC lathe (original manual: `doc/sb_810t_1992_06_26.pdf`).

- [`config/spinner-sb/`](config/spinner-sb/) — machine config (INI/HAL/tool table)
- [`doc/`](doc/) — original manuals, kinematics and retrofit plan
- [`tools/`](tools/) — helper scripts

## Hardware

- Mesa 7i80DB (ethernet) + 7i77 (analog out, encoders, isolated I/O)
- Analog 0-10V drives (X, Z, spindle), quadrature encoder feedback
- TBD: motors, screws, spindle encoder

analog input of the Siemens servo drives:
 
 main spindle servo: 
 0-10V: white green / white yellow 
 enable: white red / white orange

x axis:
 0-10V: orange / red
 enable: black / brown

z axis:
 0-10V: white / gray
 enable: blue / violet

hand wheel: X02842
 5V 1 yellow
 GND 2 brown
 /B  3 white
 /A 4 gray