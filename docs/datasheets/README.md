# Hojas de datos

Documentacion de fabricante de los componentes usados en la placa. Se recomienda
guardar aqui la copia en PDF de cada documento (la descarga automatica no estaba
disponible al preparar esta version).

| Componente | Documento | Datos usados en el diseno |
| --- | --- | --- |
| OP07CP (U1, U2) | [Texas Instruments, OP07C/OP07D Precision Operational Amplifiers](https://www.ti.com/lit/ds/symlink/op07c.pdf) | Alimentacion +-9 V (rango +-3 a +-18 V), offset de entrada 60 uV tipico (max. 150 uV), deriva 0.5 uV/C, CMRR min. 100 dB, slew rate 0.3 V/us, excursion de salida aprox. +-(Vs - 2) V, mismo pinout DIP-8 que el 741 |
| ESP32-S3 | [Espressif, ESP32-S3 Series Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf) | ADC SAR de 12 bits, ADC1 en GPIO1-10, rango con atenuacion de 12 dB aprox. 0-3.1 V, tension absoluta maxima en pines -0.3 V a 3.6 V |
| ESP32-S3-WROOM-1 N16R8 | [Espressif, ESP32-S3-WROOM-1/1U Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) | 16 MB flash QIO, 8 MB PSRAM octal (GPIO35-37 reservados) |
| ESP32-S3-DevKitC-1 | [Espressif, User Guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide.html) | Distribucion de pines 2 x 22; GPIO20 = ADC2_CH9 y D+ del USB nativo (por eso se usa el conector UART) |
| Advancer Technologies Muscle Sensor V3 | [Muscle Sensor v3 Users Manual](https://cdn.sparkfun.com/datasheets/Sensors/Biometric/Muscle%20Sensor%20v3%20Users%20Manual.pdf) | Alimentacion simetrica +-Vs (recomendado +-9 V), salida SIG = envolvente rectificada y suavizada (0 a +Vs), ganancia ajustable por trimpot |
