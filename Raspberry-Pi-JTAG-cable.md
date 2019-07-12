Reference: https://sysprogs.com/VisualKernel/tutorials/raspberry/jtagsetup/

## JTAG 20-pin Header

From https://www.olimex.com/Products/ARM/JTAG/_resources/ARM-USB-TINY_and_TINY_H_manual.pdf

| PIN# | Signal  | Signal | Pin# |
| ---: | :---    | :---   | ---: |
|    1 | VREF    | VREF   |    2 |
|    3 | TTRST_N | GND    |    4 |
|    5 | TTDI    | GND    |    6 |
|    7 | TTMS    | GND    |    8 |
|    9 | TTCK    | GND    |   10 |
|   11 | TRTCK   | GND    |   12 |
|   13 | TTDO    | GND    |   14 |
|   15 | TSRST_N | GND    |   16 |
|   17 | NC      | GND    |   18 |
|   19 | TGT PWR | GND    |   20 |

Pins 1 and 2 of the JTAG connector are a voltage reference that probes if the target is already
powered by another source. If it is not, the ARM-USB-TINY-H would attempt to power it by putting 5V at
pin 19 of the connector.

## Raspberry Pi GPIO Header

| PIN# | Signal       | Signal       | Pin #|
| ---: | :---         | :---         | ---: |
|    1 | 3V3          | 5V           |    2 |
|    3 | GPIO2/SDA    | 5V           |    4 |
|    5 | GPIO3/SCL    | GND          |    6 |
|    7 | GPIO4/GCLK0  | GPIO14/TxD   |    8 |
|    9 | GND          | GPIO15/RxD   |   10 |
|   11 | GPIO17       | GPIO18/PWM0  |   12 |
|   13 | GPIO27       | GND          |   14 |
|   15 | GPIO22       | GPIO23       |   16 |
|   17 | 3V3          | GPIO24       |   18 |
|   19 | GPIO10/MOSI0 | GND          |   20 |
|   21 | GPIO9/MISO0  | GPIO25       |   22 |
|   23 | GPIO11/SCLK0 | GPIO8/#CE0   |   24 |
|   25 | GND          | GPIO7/#CE1   |   26 |
|   27 | GPIO0/ID_SD  | GPIO1/ID_SC  |   28 |
|   29 | GPIO5/GCLK1  | GND          |   30 |
|   31 | GPIO6/GCLK2  | GPIO12/PWM0  |   32 |
|   33 | GPIO13/PWM1  | GND          |   34 |
|   35 | GPIO19/MISO1 | GPIO16       |   36 |
|   37 | GPIO26       | GPIO20/MOSI1 |   38 |
|   39 | GND          | GPIO21/SCLK1 |   40 |
