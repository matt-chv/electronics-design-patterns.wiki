# Ideas 

some ideas about the functions (independant of topology, continuous or discrete time, ...)


## Functions

* Convertors
    * A2D:
        * voltage to digital (most often simply refered to as `ADC`)
        * current to digital
        * time to digital (TDC)
    * D2A
        * DAC
    * A2A
       * voltage to voltage: buck, boost, sepic, AC/DC, ...
       * current to voltage: TransImpedance, ...
       * summary in below table

|input\output | voltage       | current         | time | frequency | digital |
|-------------|---------------|-----------------|------|-----------|---------|
| voltage     | buck/boost/...| transconductance|------|-----------|---------|
| current     | TIA           | -               | ?    |   ?       | i-ADC   |
| time        | integrator    | ?               | pulse shrinking/ delay / pulse spreading |   ?       | TDC     |
| frequency   | F2V           | ?               | ?    | PLL, DLL, ... | FDC     |
| digital     | DAC           | i-DAC           | PWM? | PWM       | DSP     |

        * voltage convertors (buck, boost, ...)
        * voltage to frequency
        * 


        

* filters
    * linear: LP / HP / BP ...
    * non linear:
        * deadband
        * hysteresis
        * rate limiter
        * saturation

* logic
    * and / or / xor / ...
    * if then else
    
* events
    * edge triggered
    * flip flop: SR/JK
    * zero cross detect / - to + / + to - or ZCD
    * time delay
    
* signal routing
    * look-up tables (many to many)
    * DEMUX (1 to many)
    * MUX (many to 1)
    * switch (1 to 1)
    
* maths
    * abs value
    * sign
    * sqrt
    * summation
    * exponential
    * gain block
    * log10
    * min / max
    * product
    * greater than / lesser than
    * derivative
    * integral