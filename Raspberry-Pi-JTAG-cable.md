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

| PIN# | Signal         | Signal         | Pin #|
| ---: | :---           | :---           | ---: |
|    1 | 3V3            | 5V             |    2 |
|    3 | GPIO2 _SDA_    | 5V             |    4 |
|    5 | GPIO3 _SCL_    | GND            |    6 |
|    7 | GPIO4 _GCLK0_  | GPIO14 _TxD_   |    8 |
|    9 | GND            | GPIO15 _RxD_   |   10 |
|   11 | GPIO17         | GPIO18 _PWM0_  |   12 |
|   13 | GPIO27         | GND            |   14 |
|   15 | GPIO22         | GPIO23         |   16 |
|   17 | 3V3            | GPIO24         |   18 |
|   19 | GPIO10 _MOSI0_ | GND            |   20 |
|   21 | GPIO9 _MISO0_  | GPIO25         |   22 |
|   23 | GPIO11 _SCLK0_ | GPIO8 _#CE0_   |   24 |
|   25 | GND            | GPIO7 _#CE1_   |   26 |
|   27 | GPIO0 _ID\_SD_ | GPIO1 _ID\_SC_ |   28 |
|   29 | GPIO5 _GCLK1_  | GND            |   30 |
|   31 | GPIO6 _GCLK2_  | GPIO12 _PWM0_  |   32 |
|   33 | GPIO13 _PWM1_  | GND            |   34 |
|   35 | GPIO19 _MISO1_ | GPIO16         |   36 |
|   37 | GPIO26         | GPIO20 _MOSI1_ |   38 |
|   39 | GND            | GPIO21 _SCLK1_ |   40 |
