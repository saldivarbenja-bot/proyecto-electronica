# Bitacora del proyecto

Registro cronologico de decisiones, cambios y pruebas. Las entradas de la Parte III
que dependen de mediciones en banco deben completarse con fecha, responsable y valor.
Los responsables de la Parte III siguen la reparticion de tareas definida en la Parte I.

| Fecha | Etapa | Responsable | Registro |
| --- | --- | --- | --- |
| Parte I | Parte I | Grupo | Etapa netamente investigativa: revision de proyectos de EMG con microcontrolador (ver Referencias del README) para basar en ellos la PCB. Propuesta inicial con Arduino Uno y fuente de prueba externa (senal simulada). No se armo un montaje en protoboard. |
| 2026-10-16 | Parte II | Grupo | Cambio de alcance: electrodos de superficie reales en lugar de senal simulada (realismo y demostracion). |
| 2026-10-16 | Parte II | Grupo | Cambio de plataforma: ESP32-S3-N16R8 en lugar de Arduino Uno (diseno compacto, ADC de 12 bits, USB/Wi-Fi/BT). |
| 2026-11-03 | Parte II | Grupo | Esquematico y PCB en KiCad 10: reglas CNC 0.8 mm de ancho y separacion, ruteo en B.Cu. Entrega del informe. |
| 2026-11-04 | Parte II | Grupo | DRC: 0 pads sin conectar, 1 advertencia (pista GND colgante). Exportacion de Gerber y taladros. |
| 2026-11-28 | Parte III | Grupo | Reorganizacion del repositorio segun la pauta (docs/informes, bitacora, firmware/, software/, LICENSE). |
| 2026-11-28 | Parte III | Grupo | Se asignan valores explicitos a R1-R6 en el BOM. Corrige la limitacion de nomenclatura generica de la Parte II (valores corregidos el 2026-12-01, ver abajo). Los archivos de KiCad se mantienen como en la Parte II. |
| 2026-11-28 | Parte III | Grupo | Revision del archivo de PCB: 3 puentes modelados en F.Cu con 6 vias (GND, +9V y salida de U2), 2 tramos GND de 0.2 mm, sin agujeros de montaje de 3.2 mm en el archivo, conectores del ESP32 de 1x22 (placa de 44 pines). Ver README, seccion Estado. |
| 2026-11-28 | Parte III | Grupo | Revision contra la pauta oficial de la Parte III: trazabilidad con los requerimientos de la Parte I, indicacion de si el sistema funciona sin aplicacion externa, partes del flujo sin comprobar en cada respaldo y preguntas individuales de firmware/software. |
| [COMPLETAR] | Parte III | Manuel S. | Fabricacion CNC y montaje: continuidad, ausencia de cortos +9V/-9V/GND, instalacion de los 3 puentes. |
| 2026-12-01 | Parte III | Grupo | Se reemplazan el firmware y el software por los codigos usados en la medicion de EMG: firmware/emg_esp32s3/emg_esp32s3.ino (GPIO20 = ADC2_CH9, 1 kHz, 500000 baudios, comandos START/STOP/INFO, reconstruccion /0.3486, linea base alfa 0.05, envolvente alfa 0.03, fallas de saturacion alta y sin senal) y software/interfaz_emg.py (senal, envolvente, FFT, alertas, perdida de comunicacion 1 s, CSV de la ventana de 2 s). Se eliminan el firmware y el monitor anteriores con sus pruebas. |
| 2026-12-01 | Parte III | Grupo | Valores de R1-R6 corregidos segun la ganancia del firmware de medicion (3.3k/6.8k)(6.8k/6.8k)(5.1k/(2k+5.1k)) = 0.3486: R1=6.8k, R2=3.3k, R3=R4=6.8k, R5=2k, R6=5.1k. Se asumio que la etapa de 3.3k/6.8k es U1; confirmar contra la placa montada. |
| 2026-12-01 | Parte III | Grupo | U1 y U2 son OP07CP (amplificadores de precision, mismo pinout DIP-8 que el 741); se actualizan BOM, README, guia y hojas de datos. El esquematico y la PCB conservan el simbolo LM741 y las resistencias genericas. |
| 2026-12-01 | Parte III | Grupo | Presentacion final de 9 diapositivas (Canva), exportada a docs/informes/presentacion/ como PPTX (con el video incrustado en la diapositiva 8, porque la exportacion PPTX de Canva lo reemplaza por una imagen) y PDF; video en docs/informes/registros/req2_video.mp4. Guion y tiempos de la guia ajustados. Se eliminan el PPTX y el generador anteriores. |
| [COMPLETAR] | Parte III | Grupo | Fecha de la medicion de EMG con los codigos del repositorio: ____. |
| [COMPLETAR] | Parte III | Manuel S. | Tension maxima en J4.4 con el sensor al maximo: valor medido ____ V (calculado <= 3.14 V). |
| [COMPLETAR] | Parte III | Grupo | REQ-1 ensayo previo: ___/5 contracciones visibles en la envolvente, ___ aumentos en 10 s de reposo. |
| [COMPLETAR] | Parte III | Grupo | REQ-2 ventanas CSV y video (docs/informes/registros/): envolvente contraccion/reposo = ___ (criterio >= 10). |
