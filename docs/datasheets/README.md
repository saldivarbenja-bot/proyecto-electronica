# Hojas de datos

Documentación de los fabricantes de los componentes utilizados en el sistema. Se recomienda guardar en esta carpeta una copia en PDF de cada documento.

| Componente | Documento | Datos utilizados en el diseño |
| --- | --- | --- |
| OP07CP (U1, U2) | [Texas Instruments, OP07C/OP07D Precision Operational Amplifiers](https://www.ti.com/lit/ds/symlink/op07c.pdf) | Alimentación ±9 V (rango ±3 a ±18 V); offset de entrada de 60 µV típico (150 µV máximo); deriva de 0.5 µV/°C; CMRR mínimo de 100 dB; slew rate de 0.3 V/µs; excursión de salida de aproximadamente ±(Vs − 2) V; pinout DIP-8 idéntico al del 741 |
| ESP32-S3 | [Espressif, ESP32-S3 Series Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf) | ADC SAR de 12 bits; ADC1 en GPIO1–GPIO10 y ADC2 en GPIO11–GPIO20; rango de aproximadamente 0–3.1 V con la máxima atenuación; tensión absoluta en los pines de −0.3 V a 3.6 V |
| ESP32-S3-WROOM-1 N16R8 | [Espressif, ESP32-S3-WROOM-1/1U Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) | 16 MB de flash QIO y 8 MB de PSRAM octal (GPIO35–GPIO37 reservados) |
| ESP32-S3-DevKitC-1 | [Espressif, User Guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide.html) | Distribución de pines 2 × 22; GPIO20 corresponde a ADC2_CH9 y a la línea D+ del USB nativo, por lo que se utiliza el conector UART |
| Advancer Technologies Muscle Sensor V3 | [Muscle Sensor v3 Users Manual](https://cdn.sparkfun.com/datasheets/Sensors/Biometric/Muscle%20Sensor%20v3%20Users%20Manual.pdf) | Alimentación simétrica ±Vs (recomendado ±9 V); salida SIG igual a la envolvente rectificada y suavizada (0 a +Vs); ganancia ajustable mediante trimpot |
