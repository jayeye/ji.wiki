Reference: https://sysprogs.com/VisualKernel/tutorials/raspberry/jtagsetup/

## JTAG 20-pin Header

From https://www.olimex.com/Products/ARM/JTAG/_resources/ARM-USB-TINY_and_TINY_H_manual.pdf
<p style="color:red">abcd</p>


| PIN# | Signal  | Pin #| Signal |
| ---: | :---    | ---: | :--- |
|    1 | VREF    |    2 | VREF |
|    3 | TTRST_N |    4 | GND  |
|    5 | TTDI    |    6 | GND  |
|    7 | TTMS    |    8 | GND  |
|    9 | TTCK    |   10 | GND  |
|   11 | TRTCK   |   12 | GND  |
|   13 | TTDO    |   14 | GND  |
|   15 | TSRST_N |   16 | GND  |
|   17 | NC      |   18 | GND  |
|   19 | TGT PWR |   20 | GND  |

Pins 1 and 2 of the JTAG connector are a voltage reference that probes if the target is already
powered by another source. If it is not, the ARM-USB-TINY-H would attempt to power it by putting 5V at
pin 19 of the connector.
