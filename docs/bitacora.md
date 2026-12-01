# Bitácora del proyecto

Registro cronológico de las decisiones, los cambios y las pruebas del proyecto. Las entradas que dependen de mediciones en banco se completan con fecha, responsable y valor medido. Las responsabilidades de la Parte III siguen la repartición de tareas definida en la Parte I.

## Registro

| Fecha | Etapa | Responsable | Registro |
| --- | --- | --- | --- |
| Parte I | Parte I | Grupo | Etapa netamente investigativa: revisión de proyectos de EMG con microcontrolador (ver las referencias del README) como base para el diseño de la PCB. Propuesta inicial con Arduino Uno y señal de prueba simulada. No se realizó un montaje en protoboard. |
| 2026-10-16 | Parte II | Grupo | Cambio de alcance: electrodos de superficie reales en lugar de la señal simulada, por realismo y valor demostrativo. |
| 2026-10-16 | Parte II | Grupo | Cambio de plataforma: ESP32-S3-N16R8 en lugar de Arduino Uno, por diseño compacto, ADC de 12 bits y conectividad USB, Wi-Fi y Bluetooth. |
| 2026-11-03 | Parte II | Grupo | Esquemático y PCB en KiCad 10 con reglas CNC de 0.8 mm de ancho y separación, y ruteo en B.Cu. Entrega del informe de la Parte II. |
| 2026-11-04 | Parte II | Grupo | DRC: 0 pads sin conectar y 1 advertencia (pista GND colgante). Exportación de archivos Gerber y de taladrado. |
| 2026-11-28 | Parte III | Grupo | Reorganización del repositorio según la estructura de la pauta (README, LICENSE, `docs/`, `electronica/`, `firmware/`, `software/`). |
| 2026-11-28 | Parte III | Grupo | Revisión del archivo de PCB: 3 conexiones modeladas en F.Cu con 6 vías (GND, +9 V y salida de U2), 2 tramos GND de 0.2 mm, ausencia de agujeros de montaje de 3.2 mm y conectores del ESP32 de 1 × 22 (placa de 44 pines). Ver la sección 1.3 del README. |
| 2026-12-01 | Parte III | Grupo | Incorporación del firmware y del software utilizados en la medición de EMG: `firmware/emg_esp32s3/emg_esp32s3.ino` (GPIO20 = ADC2_CH9, 1 kHz, 500 000 baudios, comandos START/STOP/INFO, reconstrucción ÷ 0.3486, línea base con α = 0.05, envolvente con α = 0.03, detección de saturación alta y de falta de señal) y `software/interfaz_emg.py` (señal, envolvente, FFT, alertas, pérdida de comunicación a 1 s y registro CSV de la ventana de 2 s). |
| 2026-12-01 | Parte III | Grupo | Valores de los componentes en el BOM: R1 = 6.8 kΩ, R2 = 3.3 kΩ, R3 = R4 = 6.8 kΩ, R5 = 2 kΩ, R6 = 5.1 kΩ, según la ganancia del firmware (3.3k/6.8k)·(6.8k/6.8k)·(5.1k/(2k + 5.1k)) = 0.3486; U1 y U2 son OP07CP, con el mismo pinout DIP-8 que el 741. Se asume que la etapa de 3.3k/6.8k corresponde a U1; debe confirmarse en la placa montada. Los archivos de KiCad se conservan como en la Parte II. |
| 2026-12-01 | Parte III | Grupo | Presentación final de 9 diapositivas: `docs/informes/Parte_III_Presentacion.pptx`, con el video incrustado en la diapositiva 8, y `Parte_III_Presentacion.pdf`. Video de la medición en `docs/informes/registros/Parte_III_Video_medicion_EMG.mp4`. Guion y tiempos de la guía de defensa ajustados a la presentación. |
| 2026-12-01 | Parte III | Grupo | README en formato formal según los apartados de la pauta (estado y versión, arquitectura, firmware, software y comprobación inicial), con anexos de validación, condiciones de uso y estructura. Informes renombrados por entrega, con índice en `docs/informes/README.md`. |

## Registros pendientes

| Fecha | Etapa | Responsable | Registro |
| --- | --- | --- | --- |
| [COMPLETAR] | Parte III | Manuel S. | Fabricación CNC y montaje: continuidad, ausencia de cortos entre +9 V, −9 V y GND, e instalación de los 3 puentes. |
| [COMPLETAR] | Parte III | Grupo | Fecha de la medición de EMG con los códigos del repositorio: ____. |
| [COMPLETAR] | Parte III | Manuel S. | Tensión máxima en J4.4 con el sensor al máximo: valor medido ____ V (calculado ≤ 3.14 V). |
| [COMPLETAR] | Parte III | Grupo | REQ-1, ensayo previo: ___ de 5 contracciones visibles en la envolvente y ___ aumentos durante 10 s de reposo. |
| [COMPLETAR] | Parte III | Grupo | REQ-2, ventanas CSV y video: razón de envolventes contracción/reposo = ___ (criterio ≥ 10). |
