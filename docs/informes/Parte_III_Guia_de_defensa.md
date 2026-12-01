# Guía de estudio para la defensa oral. Parte III

Sistema de adquisición de señales EMG. Grupo 5, Electrónica para Ingeniería Biomédica, Sección 1, UDD.

Versión defendida: etiqueta `v3.0-defensa` del repositorio [saldivarbenja-bot/proyecto-electronica](https://github.com/saldivarbenja-bot/proyecto-electronica).

Esta guía usa los valores reales del repositorio: la netlist extraída del `.kicad_pcb`, el firmware [`firmware/emg_esp32s3/emg_esp32s3.ino`](../../firmware/emg_esp32s3/emg_esp32s3.ino) y la interfaz [`software/interfaz_emg.py`](../../software/interfaz_emg.py), que son los códigos usados en la medición de EMG. Los campos marcados **[COMPLETAR]** dependen de mediciones en banco y deben llenarse antes de la defensa: no presentar valores inventados.

## 0. Qué evalúa la pauta y dónde está la evidencia

Todos los equipos reciben una pregunta sobre el código y otra sobre validación, y **cada integrante debe responder al menos una pregunta técnica**. El 10 % individual se evalúa con la respuesta de cada integrante sobre el firmware o el software y su relación con el resto del sistema (ver sección 7).

| Criterio (peso) | Evidencia que mostramos |
| --- | --- |
| Firmware y software (20 % + 10 % individual) | Diapositiva 9 (diagrama del firmware), recorrido de una muestra (sección 5), decisiones justificadas (sección 6.3) y comportamiento ante fallas (bloque 3 del guion) |
| Demostración y validación (25 %) | Diapositiva 7 con REQ-1 en vivo y diapositiva 8 con el video y REQ-2, con los cinco campos de la pauta (sección 3) |
| Integración electrónica y fabricación (15 %) | Diapositiva 6, netlist y niveles de señal del README, reglas CNC, DRC, puentes y orientación (bloque 3 del guion) |
| Repositorio y README (15 %) | Estructura de la Parte II, etiqueta `v3.0-defensa`, los 5 apartados del README |
| Alcance y condiciones de uso (10 %) | Diapositivas 3 y 5, y las condiciones de uso del bloque 3. **No tienen diapositiva propia**: se dicen volviendo a la diapositiva 3 |
| Comunicación oral (5 %) | Guion cronometrado y respuestas con datos (secciones 2 y 6) |

---

## 1. Reparto de tiempos (15 min)

La presentación tiene 9 diapositivas. La demostración en vivo y la defensa técnica se apoyan en ellas: las diapositivas 3, 6 y 9 se vuelven a mostrar en el bloque 3. Cada integrante habla 5 minutos.

| Bloque | Tiempo | Diapositivas | Expositor | Minuto |
| --- | --- | --- | --- | --- |
| 1. Presentación | 4:00 | 1–6 | Benjamín Saldivar | 0:00–4:00 |
| 2. Demostración y validación | 5:00 | 7 (y demostración en vivo) y 8 | Manuel Sepúlveda (3:30) y Marcelo de la Fuente (1:30) | 4:00–9:00 |
| 3. Defensa técnica y uso | 6:00 | 9, y se vuelve a la 6 y a la 3 | Marcelo de la Fuente (3:30), Benjamín Saldivar (1:00), Manuel Sepúlveda (1:30) | 9:00–15:00 |

| Integrante | Tiempo total |
| --- | --- |
| Benjamín Saldivar | 4:00 + 1:00 = 5:00 |
| Manuel Sepúlveda | 3:30 + 1:30 = 5:00 |
| Marcelo de la Fuente | 1:30 + 3:30 = 5:00 |

| Diapositiva | Contenido | Quién | Minuto |
| --- | --- | --- | --- |
| 1 | Portada | Benjamín | 0:00–0:30 |
| 2 | Problema clínico | Benjamín | 0:30–1:10 |
| 3 | Alcance final | Benjamín | 1:10–1:50 |
| 4 | Evolución del proyecto | Benjamín | 1:50–2:30 |
| 5 | Trazabilidad con la Parte I | Benjamín | 2:30–3:10 |
| 6 | Diagrama de bloques · Hardware | Benjamín | 3:10–4:00 |
| 7 | Flujo completo + REQ-1 en vivo | Manuel | 4:00–7:30 |
| 8 | Video sincronizado + REQ-2 | Marcelo | 7:30–9:00 |
| 9 | Diagrama de bloques · Firmware, software y fallas | Marcelo | 9:00–12:30 |
| 6 (de nuevo) | Integración electrónica y fabricación CNC | Benjamín | 12:30–13:30 |
| 3 (de nuevo) | Condiciones de uso y protecciones | Manuel | 13:30–15:00 |

### 1.1 Qué cambió respecto de los requerimientos de la Parte I

| Parte I | Versión final | Por qué |
| --- | --- | --- |
| Baterías de 9 V con conversores DC-DC | ±9 V directo de dos baterías, sin DC-DC | Los módulos funcionan a ±9 V; sin ruido de conmutación |
| Amplificador de instrumentación de alto CMRR | Lo aporta el Muscle Sensor V3 | Los OP07CP solo invierten y escalan |
| Pasabanda + notch analógico de 50 Hz | Envolvente del V3 + pasaaltos (≈ 8 Hz) y envolvente (≈ 5 Hz) digitales | Sin notch de 50 Hz; el espectro de la interfaz permite ver si aparece zumbido de red |
| ADC de 10 bits como mínimo | ADC de 12 bits a 1 kHz | Cumplido con margen |
| Envío UART/USB y gráfica en tiempo real | CSV de cada muestra a 500 000 baudios + `interfaz_emg.py` | Cumplido; se agregó el espectro FFT y las alertas de falla |
| Prueba de contracción isométrica | REQ-1 y REQ-2 | Mismo plan de pruebas, ahora con criterios cuantitativos |

Antes de empezar: ESP32-S3 programado, baterías medidas (≥ 8.5 V cada una), electrodos nuevos ya puestos en el voluntario, portátil **desenchufado** de la red, ESP32-S3 conectado por el conector **COM/UART**, constante `PUERTO` de `interfaz_emg.py` ajustada al puerto de la placa, la interfaz abierta (sin presionar Iniciar), y los CSV de respaldo abiertos en otra ventana. Tener la PCB montada a mano para mostrarla en el bloque 3.

---

## 2. Guion

La presentación está en Canva (9 diapositivas). En esta carpeta se encuentran [`Parte_III_Presentacion.pptx`](Parte_III_Presentacion.pptx), con el video incrustado en la diapositiva 8 (se reproduce con un clic en PowerPoint), y [`Parte_III_Presentacion.pdf`](Parte_III_Presentacion.pdf), donde el video aparece como imagen fija. El video se encuentra también en [`registros/Parte_III_Video_medicion_EMG.mp4`](registros/Parte_III_Video_medicion_EMG.mp4). Las diapositivas no muestran quién expone ni el tiempo; esa información está en las notas del orador y en este guion.

### Bloque 1. Presentación (Benjamín, 4:00)

**Diapositiva 1. Portada (0:00–0:30)**
"Buenos días. Somos el grupo 5 de Electrónica Biomédica, sección 1: Marcelo de la Fuente, Manuel Sepúlveda y yo, Benjamín Saldivar. Presentamos un sistema de adquisición de señales EMG de superficie que muestra en tiempo real la actividad de un músculo y avisa cuando la adquisición falla. Todo el diseño, el firmware y el software están en el repositorio del enlace, y la versión que mostramos hoy es la etiqueta v3.0-defensa."

**Diapositiva 2. Problema clínico (0:30–1:10)**
"La señal EMG de superficie mide de decenas de microvoltios a pocos milivoltios, su contenido útil está entre 20 y 500 Hz y llega mezclada con el zumbido de 50 Hz de la red y con el ruido de movimiento. Para mostrarla en un microcontrolador hay que amplificarla, rectificarla, escalarla al rango de 0 a 3.3 V del ADC y hacerlo sin exponer a la persona a la red eléctrica."

**Diapositiva 3. Alcance final (1:10–1:50)**
"Nuestro alcance final es un prototipo de banco que capta el bíceps con electrodos, acondiciona la señal con una etapa analógica alimentada por baterías, la digitaliza a 1 kHz en un ESP32-S3 y la muestra en una interfaz de PC: la señal reconstruida, su envolvente, su espectro y las alertas de falla, con la opción de guardar los datos en CSV. No es un equipo de diagnóstico: no mide fuerza ni decide automáticamente si hay contracción; eso lo juzga quien mira la envolvente."

**Diapositiva 4. Evolución del proyecto (1:50–2:30)**
"La Parte I fue netamente investigativa: buscamos proyectos de EMG con microcontrolador que se asociaran a nuestra temática y planteamos una propuesta con un Arduino Uno y una señal de prueba simulada, en la que basamos nuestra PCB. Desde ahí el proyecto cambió en tres puntos, cada uno con una razón técnica. Uno: usamos electrodos reales en lugar de la señal simulada, porque la validación con una persona es la que demuestra que la cadena completa funciona. Dos: cambiamos el Arduino Uno por un ESP32-S3-N16R8, con ADC de 12 bits calibrado de fábrica, USB y radio para una futura transmisión inalámbrica. Tres: construimos directamente una PCB fresada en CNC, sin pasar por un montaje en protoboard, porque los cables sueltos actúan como antena de 50 Hz y producen falsos contactos."

**Diapositiva 5. Trazabilidad con la Parte I (2:30–3:10)**
"Retomamos cada requerimiento de la Parte I. Cuatro se cumplen o se retoman. Uno cambió: no usamos conversores DC-DC, porque los módulos funcionan directamente a ±9 V. Y uno es parcial: no hay notch de 50 Hz; el firmware aplica un pasaaltos de unos 8 Hz y una envolvente de unos 5 Hz, y el espectro de la interfaz permite ver si aparece el zumbido de la red."

**Diapositiva 6. Diagrama de bloques · Hardware (3:10–4:00)**
"Los electrodos captan la señal; el Muscle Sensor V3 la amplifica en modo diferencial, la rectifica y entrega la envolvente. Siguen dos OP07CP inversores: el primero con ganancia 0.485, con 6.8k y 3.3k, y el segundo con ganancia uno, con dos de 6.8k. Luego un divisor de 2k y 5.1k que multiplica por 0.718. La ganancia total es 0.3486, elegida para que todo el rango del sensor, hasta unos 8.9 V, quepa en los 3.1 V del ADC. La señal entra al ESP32-S3 por GPIO20. Todo se alimenta con dos baterías de 9 V en serie con punto medio a tierra, y el ESP32 comparte con la placa solo la tierra y la señal. Le paso la palabra a Manuel para la demostración."

### Bloque 2. Demostración y validación (Manuel 3:30, Marcelo 1:30)

**Diapositiva 7. Flujo completo y REQ-1 en vivo (4:00–7:30, Manuel)**
"La entrada es la contracción del bíceps de nuestro voluntario. El ESP32-S3 muestrea a 1 kHz, reconstruye la tensión del sensor, calcula la envolvente y detecta saturación o falta de señal. La salida es la interfaz del PC: arriba la señal reconstruida en azul y la envolvente en rojo, abajo el espectro, y arriba el estado de la adquisición. El criterio de aceptación de REQ-1 es que las 5 contracciones se vean en la envolvente, al menos 3 veces sobre el reposo, y que no haya aumentos equivalentes en 10 segundos de reposo. La referencia son mis órdenes de contraer y soltar."

Pasar a la interfaz y ejecutar:
1. Con el brazo relajado, presionar **Iniciar**: estado `OK` y envolvente baja.
2. 10 s de reposo contando en voz alta: la envolvente no debe mostrar aumentos como los de una contracción.
3. Cinco contracciones de 2 s con 3 s de pausa, a la cuenta de "contrae / suelta".
4. Guardar una ventana CSV durante una contracción y otra en reposo, y presionar **Detener**.

"Obtuvimos ___ de 5 contracciones visibles y ___ aumentos en reposo, por lo que REQ-1 [se cumple / no se cumple]. Marcelo muestra el registro previo."

**Diapositiva 8. Video sincronizado y REQ-2 (7:30–9:00, Marcelo)**
"Este video es el ensayo que grabamos el [COMPLETAR fecha]: a la izquierda el voluntario y a la derecha la interfaz, al mismo tiempo. Cada contracción eleva la señal y la envolvente, y al relajar vuelven a la línea base. El segundo requerimiento no se juzga a simple vista: la envolvente media en contracción debe ser al menos 10 veces la envolvente media en reposo, es decir 20 dB. Lo calculamos con las ventanas CSV guardadas por la interfaz: reposo ___ mV, contracción ___ mV, razón ___, es decir ___ dB, por lo que REQ-2 [se cumple / no se cumple]. En el espectro también se ve un pico en 50 Hz: es la interferencia de la red, que no filtramos con un notch."

### Bloque 3. Defensa técnica y condiciones de uso (Marcelo 3:30, Benjamín 1:00, Manuel 1:30)

**Diapositiva 9. Firmware, software y fallas (9:00–12:30, Marcelo)**
*Adquisición (≈ 1 min).* "El firmware es `emg_esp32s3.ino`. Espera el comando START que envía la interfaz; desde ese momento `loop()` usa un planificador con `micros()` para tomar una muestra cada 1 ms, y si se atrasa más de 5 periodos se resincroniza. La lectura usa `analogReadMilliVolts()` en GPIO20, con la calibración de fábrica y atenuación de 11 dB: de 0 a 3.1 V con 12 bits, unos 0.76 mV por cuenta. GPIO20 es el canal 9 del ADC2, que funciona porque no usamos Wi-Fi; como también es la línea D+ del USB nativo, conectamos la placa por el conector UART."

*Procesamiento (≈ 1 min 30 s).* "Cada muestra pasa por `procesarYEnviarMuestra()`, que son los bloques 2 a 6 del diagrama: se divide por 0.3486 para reconstruir la tensión del sensor; se estima la línea base con un promedio exponencial de α = 0.05, unos 8 Hz, y se resta, lo que funciona como pasaaltos y elimina el nivel de reposo y la deriva; se rectifica; y se suaviza con α = 0.03, unos 5 Hz, para obtener la envolvente. Cada muestra sale en una línea CSV con el tiempo, la tensión en el ADC, la tensión reconstruida, la envolvente y el estado, a 500 000 baudios. En el PC, `interfaz_emg.py` grafica dos segundos de señal y calcula el espectro con una FFT con ventana de Hann."

*Fallas (≈ 1 min).* "Cubrimos los tres casos de la pauta. Falta de sensor: si el ADC queda en 20 mV o menos durante 200 ms seguidos, el estado pasa a 2 y la interfaz lo muestra en naranja; si llega a 3.05 V, el estado pasa a 1, saturación, en rojo. Dato inválido: la interfaz descarta cualquier línea que no tenga cinco campos numéricos. Pérdida de comunicación: si mientras adquiere no llega nada durante 1 segundo, la interfaz muestra PÉRDIDA DE COMUNICACIÓN SERIAL. Benjamín sigue con la electrónica."

**Vuelta a la diapositiva 6. Integración electrónica y fabricación CNC (12:30–13:30, Benjamín)**
"La PCB se ruteó en B.Cu con 0.8 mm de ancho y de separación, y el DRC da cero pads sin conectar. En la revisión final encontramos y documentamos tres puntos: tres conexiones dibujadas en la cara superior, GND, +9 V y la salida de U2 hacia el divisor, que en la placa de una cara se resuelven con tres puentes de alambre entre vías; dos tramos de 0.2 mm de GND que generan la única advertencia; y faltan los agujeros de montaje en el archivo. La polaridad se identifica en la serigrafía: pin 1 de cada OP07CP, +9 V y −9 V en las borneras y el orden del conector del sensor; el ESP32 va en la orientación en que J4.4 llega a GPIO20.
Usamos OP07CP, amplificadores de precisión con offset de 60 µV típico y CMRR de al menos 100 dB; con ±9 V su salida llega a unos ±7 V y nuestra señal no pasa de 4.4 V. El rechazo del ruido de los electrodos lo hace el amplificador de instrumentación del sensor V3; los OP07CP trabajan sobre una señal ya amplificada y referida a tierra."

**Vuelta a la diapositiva 3. Condiciones de uso y protecciones (13:30–15:00, Manuel)**
"Este equipo es de banco: lo usamos solo en voluntarios del grupo, con supervisión, en sesiones cortas y en el brazo, nunca cruzando el tórax. Las baterías aíslan la etapa analógica de la red, pero el USB une la tierra del circuito, y con ella el electrodo de referencia, a la tierra del computador; por eso usamos el portátil con batería, desenchufado. Los errores previsibles son: usar el PC enchufado, invertir una batería porque no hay diodo de protección, montar el ESP32 o el conector del sensor al revés, conectar el ESP32 por el USB nativo y leer la gráfica como un diagnóstico. Antes de un uso clínico harían falta aislamiento galvánico certificado según IEC 60601-1, medición de corrientes de fuga, protección de entrada en los electrodos, protección contra polaridad invertida, monitoreo de batería y una carcasa. Gracias, quedamos atentos a sus preguntas."

---

## 3. Requerimientos verificables

### REQ-1. Respuesta a la contracción voluntaria (en vivo)

| Campo | Contenido |
| --- | --- |
| Requerimiento | La envolvente mostrada por la interfaz debe aumentar durante cada contracción voluntaria del bíceps y volver al nivel basal cuando el músculo se relaja |
| Criterio de aceptación | 5 de 5 contracciones isométricas de 2 s visibles como un aumento de la envolvente de al menos 3 veces su nivel en reposo, y ningún aumento equivalente durante 10 s de reposo previo, con estado `OK` durante toda la prueba |
| Procedimiento | Electrodos sobre el vientre del bíceps (2–3 cm entre sí) y referencia en el codo. Presionar **Iniciar** con el brazo relajado. 10 s de reposo. 5 contracciones de 2 s con 3 s de pausa, guiadas por la voz del operador. Guardar una ventana CSV en reposo y otra durante una contracción |
| Referencia empleada | Las órdenes del operador ("contrae / suelta") como patrón de tiempo, contrastadas con la envolvente en la interfaz, las ventanas CSV y el video del ensayo |
| Resultado obtenido | [COMPLETAR]: ___ de 5 contracciones visibles, ___ aumentos en reposo. Ensayo previo del [fecha]: ___ |
| ¿Se cumple? | [COMPLETAR] |

### REQ-2. Relación activación/reposo (respaldado con registro)

| Campo | Contenido |
| --- | --- |
| Requerimiento | La envolvente durante la contracción debe distinguirse claramente del nivel basal en reposo |
| Criterio de aceptación | Envolvente media en contracción ≥ 10 × la envolvente media en reposo (≥ 20 dB), calculadas sobre ventanas CSV de 2 s |
| Procedimiento | Con la interfaz, guardar al menos 3 ventanas de 2 s en reposo y 3 durante contracciones sostenidas. En cada archivo, promediar la columna `envolvente_mv` (planilla o Python). Razón = media en contracción / media en reposo; en dB, 20·log10(razón). Grabar el ensayo en video, con el brazo y la pantalla visibles al mismo tiempo |
| Referencia empleada | Los CSV guardados por `guardar_csv()` en `interfaz_emg.py` y el video sincronizado del ensayo. Verificación cruzada de la tensión en J4.4 con multímetro |
| Resultado obtenido | [COMPLETAR]: envolvente en reposo ___ mV, en contracción ___ mV, razón ___ (___ dB) |
| ¿Se cumple? | [COMPLETAR] |

### Verificación complementaria: tensión máxima en el ADC

| Campo | Contenido |
| --- | --- |
| Criterio | V(J4.4) ≤ 3.3 V con la salida del sensor en su máximo |
| Cálculo | SIG máx. ≈ 9 V × 0.485 = 4.37 V en U2.6 (sin saturar el OP07CP) × 0.718 = 3.14 V en J4.4. El firmware marca saturación desde 3.05 V en el ADC, es decir desde ≈ 8.75 V en SIG |
| Limitación | El divisor no protege ante una falla de un OP07CP: si U2 llegara a su saturación de ≈ +7 V, J4.4 quedaría en ≈ 5 V. La corrección de hardware es un Schottky o zener de 3.3 V en J4.4 |
| Procedimiento | Con el ESP32 retirado del zócalo, subir la ganancia del V3 al máximo y contraer. Medir J1.4, U2 pin 6 y J4.4 |
| Resultado | [COMPLETAR]: V(J1.4) = ___ V, V(U2.6) = ___ V, V(J4.4) = ___ V |

---

## 4. Protocolo de respaldo durante la demostración

| Situación | Señal | Acción (máximo 60 s) |
| --- | --- | --- |
| `SIN SENAL / SATURACION BAJA` | ADC ≤ 20 mV durante 200 ms | Medir J1.1 y J1.3 (±9 V), revisar sensor en J1, los 3 puentes y los electrodos; si persiste, plan B |
| `SATURACION ALTA` | ADC ≥ 3.05 V | Bajar el trimpot del V3 |
| Envolvente plana con estado `OK` | Electrodos sueltos o mal ubicados | Presionar electrodos, cambiar por nuevos |
| `PERDIDA DE COMUNICACION SERIAL` | Sin datos durante 1 s | Revisar el cable y el conector UART, cerrar y volver a abrir la interfaz |
| La interfaz no abre | Puerto ocupado o mal configurado | Cerrar el Monitor Serie del IDE y corregir `PUERTO` |
| No se recupera | | **Plan B:** mostrar las ventanas CSV y el video del ensayo previo |

Si la demostración se interrumpe, hay que decir en voz alta qué parte del flujo quedó sin comprobar:

| Nivel de respaldo | Qué sí se comprueba | Qué queda sin comprobar en vivo |
| --- | --- | --- |
| Diagnóstico con la interfaz | Detección de fallas del firmware y del enlace | Depende del punto donde se corte la cadena |
| Plan B: CSV y video del ensayo previo | Procesamiento, criterios y resultados con datos reales previos | Adquisición en vivo: electrodos → V3 → OP07CP → ADC → interfaz |
| Solo el video (falla el PC) | El comportamiento del sistema completo en el ensayo previo | Todo el funcionamiento en vivo |

Material de respaldo que debe estar en el portátil: las ventanas CSV de REQ-1 y REQ-2, el video sincronizado del ensayo, electrodos de repuesto, 2 baterías de 9 V nuevas, cable USB de repuesto y multímetro.

---

## 5. Recorrido de una muestra

Las líneas se refieren a `firmware/emg_esp32s3/emg_esp32s3.ino` y `software/interfaz_emg.py`.

| # | Dónde | Qué ocurre | Falla posible y cómo se detecta |
| --- | --- | --- | --- |
| 1 | Electrodos → V3 | Amplificación diferencial (rechazo de modo común en el V3), rectificación y suavizado. Sale la envolvente (0 a +Vs) por J1.4 | Electrodo suelto → envolvente plana |
| 2 | R1, R2, U1 | Inversor ×(−R2/R1) = −3.3k/6.8k = −0.485 → U1.6 entre 0 y ≈ −4.3 V | Sin −9 V → U1 no puede invertir → estado 2 |
| 3 | R3, R4, U2 | Inversor ×(−R4/R3) = −1 → U2.6 entre 0 y ≈ +4.3 V | Sin +9 V → U2 no entrega positivo → estado 2 |
| 4 | R5, R6 | Divisor ×5.1k/7.1k = ×0.718 → J4.4 entre 0 y ≈ 3.1 V | Puente de la salida de U2 sin soldar → estado 2 |
| 5 | `procesarComandosSerial()` (líneas 85–106) | `START` reinicia el tiempo y toma la primera lectura como línea base | Sin `START` no hay datos |
| 6 | `loop()` (líneas 116–133) | Planificador con `micros()`: una muestra cada 1000 µs; resincroniza si se atrasa más de 5 periodos | |
| 7 | `adquirirMuestraADC()` (líneas 45–47) | `analogReadMilliVolts(20)`: 12 bits, 11 dB, calibrado | |
| 8 | `procesarYEnviarMuestra()` (líneas 69–76) | Reconstrucción ÷ 0.3486, línea base (α = 0.05) y envolvente (α = 0.03) | |
| 9 | `detectarFalla()` (líneas 49–63) | Saturación alta (≥ 3050 mV) o baja / sin señal (≤ 20 mV durante 200 muestras) | Estado 1 o 2 |
| 10 | `Serial.printf()` (línea 82) | Línea CSV `tiempo_ms,v_adc_mv,v_entrada_mv,envolvente_mv,estado` | |
| 11 | `actualizar()` en `interfaz_emg.py` (líneas 122–150) | Lectura de todas las líneas disponibles cada 40 ms; validación de 5 campos numéricos; búferes de 2000 muestras | Línea mal formada → se descarta |
| 12 | `actualizar()` (líneas 153–180) | Pérdida de enlace, gráfica, FFT con ventana de Hann y texto de estado | 1 s sin datos → `PERDIDA DE COMUNICACION SERIAL` |
| 13 | `guardar_csv()` (líneas 92–102) | Guarda la ventana visible (2 s) en `registro_emg_*.csv` | |

---

## 6. Banco de preguntas y respuestas

### 6.1 Implementación

**¿Qué hace cada etapa y por qué está ahí?**
El V3 hace la parte difícil: amplificador de instrumentación con alto rechazo de modo común, rectificador y filtro que entregan la envolvente. U1 invierte y atenúa (× −0.485) y U2 vuelve a invertir con ganancia 1, de modo que la polaridad final es positiva y la etapa entrega una salida de baja impedancia. El divisor 2k/5.1k termina de ajustar la escala para que la salida máxima del sensor quede justo en el tope del ADC.

**¿Por qué la ganancia neta hasta el ADC es menor que 1 (0.3486)?**
La amplificación la hace el V3, con su trimpot. La etapa OP07CP + divisor no busca amplificar, sino adaptar el rango: la salida del V3 puede llegar a ≈ 9 V y el ADC solo admite ≈ 3.1 V con 11 dB. 3.1 V / 0.3486 ≈ 8.9 V, así que todo el rango del sensor entra sin recortar. El firmware divide por 0.3486 para volver a la escala del sensor. Admitimos que la etapa es mejorable: un solo seguidor más un divisor daría lo mismo con menos piezas.

**¿Cómo se calcula el voltaje máximo en el ADC?**
V(J4.4) = SIG × (R2/R1) × (R4/R3) × R6/(R5+R6) = SIG × 0.485 × 1 × 0.718. Con SIG = 9 V son 3.14 V. U2 solo llega a 4.37 V, lejos de su saturación de ≈ 7.5 V.

**¿Por qué alimentación simétrica de ±9 V?**
El OP07CP no es rail-to-rail y su entrada necesita margen respecto de ambos rieles; además, el V3 se diseñó para ±Vs. Dos baterías en serie con el punto medio a tierra dan +9 V, 0 y −9 V sin conversores ni conexión a la red.

**¿Qué consumo y autonomía tiene?**
Cada OP07CP consume ≈ 2.5 mA típico por rama y el V3 algunos mA, del orden de 10 mA por batería en total. Una batería alcalina de 9 V tiene del orden de 500 mAh, lo que da decenas de horas. El ESP32-S3 se alimenta por USB. [COMPLETAR con la corriente medida si se mide.]

**¿Qué cambiarían en la próxima revisión?**
Amplificador de instrumentación (INA128/AD620) u op-amp rail-to-rail de bajo offset con fuente única; condensador de ≈ 470 nF en J4.4 como filtro antialiasing (con los 1.44 kΩ de Thevenin del divisor da fc ≈ 235 Hz); diodo Schottky o zener de 3.3 V en J4.4; llevar la señal a un pin de ADC1 (GPIO1–GPIO10) para poder usar Wi-Fi y liberar el USB nativo; protección contra polaridad invertida; divisor para medir las baterías; agujeros de montaje y todo el ruteo en B.Cu. En el firmware: umbral automático con histéresis y un LED de estado.

### 6.2 Señales e interfaces

**¿Qué amplitud y ancho de banda tiene la señal en cada punto?**
Ver la tabla de niveles del README: µV–mV y 20–500 Hz en los electrodos; envolvente de baja frecuencia a la salida del V3 (0 a ≈ 9 V); 0 a ≈ 4.4 V en U2 y 0 a ≈ 3.1 V en el ADC.

**¿Por qué muestrear a 1 kHz si la envolvente es lenta?**
La envolvente del V3 varía por debajo de unas decenas de Hz, pero muestrear a 1 kHz deja el límite de Nyquist en 500 Hz: el espectro de la interfaz permite ver ruido de 50 Hz y sus armónicos o componentes de alta frecuencia que no deberían estar. Además coincide con el ancho de banda de la EMG cruda, por si en el futuro se toma la señal antes de la rectificación.

**¿Qué filtros usa el firmware y con qué frecuencia de corte?**
Dos promedios exponenciales: y[n] = (1 − α)·y[n−1] + α·x[n]. La frecuencia de corte es fc ≈ −ln(1 − α)·fs / 2π. Con α = 0.05 y fs = 1 kHz, fc ≈ 8.2 Hz (τ ≈ 20 ms): es la línea base, y restarla funciona como pasaaltos. Con α = 0.03, fc ≈ 4.9 Hz (τ ≈ 33 ms): suaviza la señal rectificada para obtener la envolvente.

**¿Por qué un pasaaltos si el V3 ya entrega la envolvente?**
Para quitar el nivel de continua (offset de los OP07CP, ≈ 0.15 mV típico en el ADC, y sobre todo el nivel de reposo del sensor) y la deriva lenta, y para que la envolvente del firmware muestre los cambios de actividad. Respuesta honesta: una contracción sostenida y muy estable eleva el nivel de `v_entrada_mv`, mientras que la envolvente del firmware responde sobre todo al inicio y a las fluctuaciones de la contracción. Por eso la interfaz grafica ambas curvas.

**¿Qué resolución tiene el ADC y cuánto representa un bit en el sensor?**
12 bits sobre ≈ 3.1 V: ≈ 0.76 mV por cuenta en el ADC, que equivale a 0.76 / 0.3486 ≈ 2.2 mV a la salida SIG del V3. El ADC del ESP32-S3 tiene un ENOB práctico de unos 9–10 bits; por eso usamos `analogReadMilliVolts()`, que aplica la calibración de fábrica.

**¿Por qué GPIO20?**
Es donde llega la pista de J4.4 con la DevKitC-1 en la orientación montada. Es ADC2_CH9: el ADC2 no se puede leer con el Wi-Fi activo, pero el firmware no lo usa. GPIO20 es también la línea D+ del USB nativo del ESP32-S3, por eso la placa se conecta por el conector UART (puente USB-serie). Si quisiéramos transmisión inalámbrica, habría que mover la señal a un pin de ADC1.

**¿Qué pasa si la salida de U2 se vuelve negativa?**
El pin del ESP32 admite como mínimo −0.3 V. El offset normal deja unos pocos mV, que el ADC lee como 0. Como el V3 entrega una envolvente positiva, U2 solo sería negativo con una falla. El firmware lo vería como estado 2 (≤ 20 mV durante 200 ms). La corrección de hardware es un Schottky a GND en J4.4.

**¿Cómo es la interfaz con el PC?**
USB serie a través del puente UART de la placa, 500 000 baudios, texto CSV. 1000 líneas por segundo de ≈ 25–28 bytes ≈ 28 kB/s, cerca del 55 % de la capacidad del enlace (50 kB/s). A 115 200 baudios no alcanzaría (11.5 kB/s). Comandos de texto: `START`, `STOP` e `INFO`; las respuestas de control empiezan con `#`.

### 6.3 Firmware y software

**¿Cómo se inicializa el sistema?**
`setup()` abre el serie a 500 000 baudios, configura el ADC (12 bits, 11 dB en GPIO20), espera 300 ms y envía `#INFO`. La placa queda detenida. Al abrir la interfaz, esta abre el puerto, vacía el búfer y envía `INFO`. Con el botón Iniciar se envía `START`: el firmware reinicia el tiempo y el contador de falta de señal, toma la primera lectura como línea base, pone la envolvente en 0 y empieza a muestrear.

**¿Cómo intercambian datos los componentes?**
Analógico: tensión continua en J4.4 (0–3.1 V). Firmware: `adquirirMuestraADC()` entrega cada muestra en mV a `procesarYEnviarMuestra()`, que llama a `detectarFalla()` y envía la línea. ESP32 → PC: texto CSV por USB serie, 1000 líneas/s. PC → ESP32: comandos de texto terminados en salto de línea.

**¿Dónde se adquiere, procesa y genera la salida?**
Adquisición: `loop()` y `adquirirMuestraADC()` en `firmware/emg_esp32s3/emg_esp32s3.ino`. Procesamiento: `procesarYEnviarMuestra()` y `detectarFalla()` en el mismo archivo. Salida: `Serial.printf()` hacia el PC, y en el PC `actualizar()` de `software/interfaz_emg.py`, que valida, grafica, calcula la FFT y muestra el estado.

**¿Cómo garantizan 1 kHz?**
Planificador por `micros()`: cuando pasan 1000 µs se suma exactamente un periodo a `ultimoMuestreoUs`, así el error no se acumula. Si el lazo se atrasa más de 5 periodos, se resincroniza en vez de intentar recuperar muestras. Limitación: no hay un contador de atrasos, y si el PC deja de leer el `printf` puede bloquear. La interfaz usa el `tiempo_ms` enviado por la placa como eje de tiempo, así que una irregularidad se vería en la gráfica. Mejora posible: timer de hardware o el modo continuo (DMA) del ADC.

**¿Cómo se decide si hay contracción?**
En esta versión no hay una decisión automática: el firmware calcula la envolvente y la interfaz la muestra; la contracción se reconoce por el aumento de la envolvente, y en la validación se cuantifica con los CSV (REQ-2). Una mejora directa sería un umbral calculado en reposo, con histéresis, y un LED de estado en la placa.

**¿Qué pasa si falta el sensor, se pierde la comunicación o llega un dato inválido?**
Sensor: con el ADC en ≤ 20 mV durante 200 ms seguidos el estado pasa a 2 y la interfaz lo muestra en naranja; un nivel ≥ 3.05 V pasa a estado 1 de inmediato (rojo). Comunicación: si mientras adquiere la interfaz no recibe datos durante 1 s, muestra `PERDIDA DE COMUNICACION SERIAL`; el firmware no detecta la ausencia del PC y sigue enviando. Dato inválido: la interfaz descarta líneas que no tengan 5 campos o con valores no numéricos, y separa los mensajes de control que empiezan con `#`.

**¿Cómo probaron el código?**
Es el código con el que hicimos la medición de EMG en el voluntario [COMPLETAR fecha]: probamos el arranque, la gráfica, la falta de señal (sin baterías), el guardado de CSV y las contracciones. No hay pruebas automáticas; es una mejora pendiente.

**¿Toda la lógica corre en el microcontrolador?**
No toda. El ESP32-S3 hace la adquisición, la reconstrucción, los filtros, la envolvente y la detección de saturación y falta de señal. El PC envía el comando de inicio, detecta la pérdida de comunicación, calcula el espectro, muestra el estado y guarda los datos. Por eso el sistema necesita la interfaz para operar.

### 6.4 Fabricación y montaje

**¿Por qué 0.8 mm de ancho y de separación?**
Es la regla de la fresadora CNC del laboratorio: la fresa aísla las pistas quitando cobre, y bajo 0.8 mm la tolerancia de la herramienta y de la profundidad puede cortar pistas o dejar puentes de cobre. Con una cara y THT se evita alinear dos caras y metalizar agujeros.

**¿La placa es realmente de una cara?**
El ruteo principal (91 tramos) está en B.Cu, pero el archivo tiene 3 conexiones en F.Cu (GND, +9 V y la salida de U2 hacia R5) entre 6 vías. En una placa de una cara se hacen como puentes de alambre por el lado de componentes. Lo detectamos en la revisión final y está documentado en el README con sus coordenadas.

**¿Qué dice el DRC?**
0 pads sin conectar y 1 advertencia: un tramo GND colgante de 0.2 mm cerca de J2. Ese tramo también está bajo la regla de 0.8 mm y se debe eliminar o ensanchar antes de fresar otra vez.

**¿Cómo identifican orientación y polaridad?**
Serigrafía con pin 1 y muesca de U1/U2; J2 pin 1 = +9 V y pin 2 = GND; J3 pin 1 = GND y pin 2 = −9 V; J1: +Vs, GND, −Vs, SIG, GND; ESP32 en la orientación en que J4.4 llega a GPIO20 y J4.22 a un pin GND. Antes de insertar los integrados se mide continuidad y que no haya corto entre +9 V, −9 V y GND.

**¿Qué revisarían antes de fabricar con la CNC?**
1) DRC sin errores con las reglas de 0.8 mm cargadas en *Board Setup > Design Rules* (ancho mínimo y separación); 2) que no queden pistas en F.Cu o, si quedan, que estén previstas como puentes; 3) que el Gerber exportado sea el de B.Cu más Edge.Cuts y los taladros (PTH y NPTH); 4) diámetros de taladro disponibles en el laboratorio; 5) contorno cerrado en Edge.Cuts y agujeros de montaje; 6) marcas de polaridad: están en F.Silkscreen y la CNC no las imprime, así que se llevan impresas en papel o se marcan a mano en la placa; 7) huellas contra los componentes físicos (paso de 2.54 mm, separación de las tiras del ESP32 de 22.86 mm).

**¿Cómo comprobaron el ancho y la separación de 0.8 mm, el ruteo por B.Cu y el DRC?**
Con las reglas del proyecto y el DRC de KiCad (reporte en `electronica/outputs/pcb_views/DRC.rpt`: 0 pads sin conectar, 1 advertencia). En la revisión final contamos además los tramos directamente desde el archivo `.kicad_pcb`: 91 tramos de 0.8 mm en B.Cu, 10 en F.Cu (los 3 puentes) y 2 tramos GND de 0.2 mm. Esos 2 tramos son la advertencia del DRC y deben corregirse antes de fresar de nuevo. Respuesta honesta: la regla de 0.8 mm no se cumple en esos 2 tramos.

**¿Cómo se identifica la orientación de un módulo al reemplazarlo?**
OP07CP: muesca o punto del pin 1 hacia la marca de la serigrafía (pin 7 = +9 V, pin 4 = −9 V). Sensor V3 en J1: pin 1 = +Vs, 3 = −Vs, 4 = SIG. ESP32-S3: en la orientación en que J4.4 llega a GPIO20; se comprueba con continuidad que J4.4 llegue a GPIO20 y J4.22 a un pin GND de la placa. Baterías: J2 pin 1 = +9 V, J3 pin 2 = −9 V. Siempre medir ±9 V en J1 antes de insertar los integrados.

**¿Por qué zócalos?**
Para no calentar los integrados al soldar, poder reemplazar un OP07CP dañado y retirar el ESP32 para medir la salida del divisor sin cargarla.

**¿Qué verificaciones hicieron después de fabricar?** [COMPLETAR según lo realizado]
Inspección visual de cortes, continuidad red por red según la netlist del README, ausencia de cortos entre rieles, tensiones en los pines 7 y 4 de cada OP07CP antes de insertar el ESP32, y la verificación de V(J4.4) ≤ 3.3 V con el sensor en su máximo.

### 6.5 Validación

**¿Qué requerimientos validaron y cómo?**
REQ-1 en vivo (5/5 contracciones visibles en la envolvente y sin aumentos en reposo) y REQ-2 con registro (razón de envolventes contracción/reposo ≥ 10). Ver la sección 3: cada uno tiene criterio, procedimiento, referencia y resultado.

**¿Por qué esos criterios?**
REQ-1 es la función principal del sistema y coincide con la prueba de contracción isométrica propuesta en la Parte I. REQ-2 cuantifica la calidad de la señal: 20 dB asegura que una contracción no se confunda con el ruido basal y deja margen para agregar un umbral automático.

**¿Cuál es la referencia de comparación?**
Para REQ-1, las órdenes temporizadas del operador y el video, donde se ven al mismo tiempo el brazo y la interfaz. Para REQ-2, el cálculo sobre las ventanas CSV y la medición con multímetro en J4.4. No contamos con un electromiógrafo clínico; un trabajo futuro sería comparar contra uno, o contra un generador de funciones con una señal de amplitud conocida.

**¿Qué limitaciones tiene la validación?**
Un solo voluntario y un músculo; la interfaz guarda solo ventanas de 2 s, no un registro continuo; no se midió la respuesta en frecuencia de la etapa analógica; la envolvente del V3 no permite un análisis espectral de la EMG (fatiga, frecuencia media); y la contracción se juzga mirando la envolvente, sin un detector automático.

**¿Qué condición queda por probar?**
Otros músculos y otros voluntarios; contracciones débiles; operación prolongada (deriva térmica y descarga de baterías); respuesta en frecuencia de la etapa analógica con un generador de funciones; comparación con un electromiógrafo de referencia; y un registro continuo de varios minutos.

**¿Cómo saben que lo que ven es EMG y no artefacto?**
El aumento de la envolvente coincide con la orden de contraer, desaparece al relajar y no aparece con el brazo quieto y relajado. Un movimiento sin contracción (mover el cable) produce picos breves de forma distinta. En el video se ven el brazo y la interfaz al mismo tiempo.

### 6.6 Uso con personas

**¿Quién operaría el equipo y en qué contexto?**
Un estudiante o docente capacitado del laboratorio, en un banco de pruebas docente, sobre un voluntario informado, con el portátil a batería. No lo operaría el propio paciente, ni se usaría en un entorno clínico.

**¿Es seguro conectarlo a una persona?**
En banco, con las condiciones definidas, el riesgo es bajo: baterías de 9 V, sin conexión a la red y corrientes de pocos mA dentro del circuito. El riesgo principal es el USB: une la tierra del circuito con la del computador, y si este está enchufado, una falla de su fuente podría derivar corriente por el electrodo de referencia. Por eso se usa el portátil desenchufado.

**¿Qué normas aplicarían para uso clínico?**
IEC 60601-1 (seguridad general de equipos electromédicos), con partes aplicadas tipo BF. Para BF, la corriente de fuga de paciente admitida en condición normal es del orden de 10 µA en continua y 100 µA en alterna. Además, compatibilidad electromagnética (IEC 60601-1-2).

**¿Qué errores de uso son previsibles?**
Portátil enchufado; batería invertida (no hay diodo de protección y puede dañar los OP07CP y el V3); ESP32 o conector del sensor montados al revés; conectar el ESP32 por el USB nativo; electrodos sobre el tórax o en piel lesionada; reutilizar electrodos; interpretar la gráfica como diagnóstico.

**¿Qué protecciones y pruebas faltan antes de usarlo fuera del banco?**
Aislamiento galvánico del enlace (ADuM3160/4160 o transmisión BLE/Wi-Fi con el equipo a batería), medición de corrientes de fuga, resistencias en serie y protección ESD/TVS en las entradas de electrodos, protección contra polaridad invertida y fusible o PTC, monitoreo de tensión de baterías, carcasa aislante, pruebas de compatibilidad electromagnética y un protocolo con consentimiento informado y aprobación ética.

**¿A quién no debe aplicarse?**
Personas con marcapasos o implantes activos, piel lesionada o alergia al gel de los electrodos; tampoco embarazadas ni menores en este prototipo.

---

---

## 7. Preguntas individuales (10 %): firmware o software y su relación con el sistema

Cada integrante debe poder responder sobre una parte del código y conectarla con el hardware.

**Benjamín (hardware ↔ firmware).** *¿Dónde aparece la electrónica dentro del firmware?*
En la constante `GANANCIA_PCB = 0.3486`, que es (R2/R1)·(R4/R3)·R6/(R5+R6) = (3.3k/6.8k)·(6.8k/6.8k)·(5.1k/7.1k). `procesarYEnviarMuestra()` divide cada lectura por ese valor para reconstruir la tensión del sensor (`v_entrada_mv`). `PIN_EMG = 20` sale del ruteo de J4.4 con la placa montada. El umbral de saturación de 3050 mV está cerca del tope del ADC con 11 dB y corresponde a ≈ 8.75 V en la salida del sensor. Si se cambia una resistencia en la placa, hay que actualizar `GANANCIA_PCB`.

**Manuel (fallas ↔ montaje).** *¿Qué ve el usuario si falta un sensor, una batería o un puente?*
Sin batería, sin sensor en J1 o sin el puente de la salida de U2, el ADC queda cerca de 0 V. `detectarFalla()` cuenta las muestras de 20 mV o menos y, a las 200 seguidas (200 ms), devuelve el estado 2. La interfaz lo recibe en la última columna del CSV y muestra `ALERTA: SIN SENAL / SATURACION BAJA` en naranja. Es la misma prueba del paso 1 de la comprobación inicial del README.

**Marcelo (adquisición ↔ PC).** *Recorra una muestra desde el ADC hasta la gráfica.*
Después de `START`, `loop()` espera a que pasen 1000 µs y llama a `adquirirMuestraADC()`, que lee `analogReadMilliVolts(20)`. `procesarYEnviarMuestra()` divide por 0.3486, resta la línea base, rectifica y suaviza para la envolvente, llama a `detectarFalla()` y envía la línea CSV con `Serial.printf()`. En el PC, `actualizar()` lee todas las líneas disponibles cada 40 ms, descarta las mal formadas, guarda las válidas en los búferes de 2000 muestras, grafica la entrada y la envolvente, calcula la FFT con ventana de Hann y actualiza el texto de estado. Si no llega nada durante 1 s, muestra la pérdida de comunicación.

---

## 8. Datos que conviene memorizar

| Dato | Valor |
| --- | --- |
| Resistencias | R1 = 6.8k, R2 = 3.3k, R3 = R4 = 6.8k, R5 = 2k, R6 = 5.1k |
| Ganancias | U1 = −0.485, U2 = −1, divisor = 0.718, total SIG→ADC = 0.3486 |
| Máximo en el ADC | ≈ 3.14 V con SIG = 9 V; U2 llega a ≈ 4.4 V, sin saturar |
| ADC | GPIO20 = ADC2_CH9, 12 bit, 11 dB, ≈ 0.76 mV/cuenta (≈ 2.2 mV en SIG) |
| Muestreo / envío | 1 kHz; cada muestra en CSV a 500 000 baudios (≈ 28 kB/s, 55 % del enlace) |
| Filtros | línea base α = 0.05 (≈ 8 Hz, pasaaltos al restarla); envolvente α = 0.03 (≈ 5 Hz) |
| Fallas | saturación alta ≥ 3050 mV (inmediato); sin señal ≤ 20 mV durante 200 ms; línea inválida descartada; PC sin datos 1 s |
| Interfaz | ventana de 2 s (2000 muestras), FFT con Hann 0–500 Hz, refresco cada 40 ms, CSV de la ventana visible |
| PCB | B.Cu, 0.8 mm / 0.8 mm, 3 puentes, DRC 0 sin conectar + 1 advertencia |
| OP07CP | offset 60 µV típ. / 150 µV máx., deriva 0.5 µV/°C, CMRR ≥ 100 dB, salida ≈ ±7 V con ±9 V, ≈ 2.5 mA, mismo pinout DIP-8 que el 741 (1 y 8 ajuste de offset, 2 −, 3 +, 4 V−, 6 salida, 7 V+) |
