# Sistema de adquisición y acondicionamiento de señales EMG

Prototipo de banco de pruebas que capta la actividad eléctrica de un músculo con electrodos de superficie, la acondiciona con una etapa analógica alimentada por baterías y la digitaliza a 1 kHz en un ESP32-S3. El ESP32-S3 reconstruye la señal del sensor, calcula su envolvente y detecta fallas de adquisición; una interfaz en Python grafica la señal, su envolvente y su espectro en tiempo real.

Grupo 5. Electrónica para Ingeniería Biomédica, Sección 1. Ingeniería Civil en Biomedicina, Universidad del Desarrollo.

| Integrante | Rol principal |
| --- | --- |
| Marcelo de la Fuente | Firmware, procesamiento de datos y software de visualización |
| Benjamín Saldivar | Diseño de la circuitería analógica, PCB y coordinación |
| Manuel Sepúlveda | Montaje, pruebas de continuidad, electrodos y seguridad eléctrica |

> Prototipo académico. No es un dispositivo médico y no debe usarse para diagnóstico ni tratamiento. Ver [Condiciones de uso](#condiciones-de-uso-con-personas).

La primera etapa fue netamente investigativa, con el fin de encontrar algún proyecto que se asociara a nuestra temática y poder basarnos en él para construir nuestra PCB.

---

## 1. Estado y versión

| Campo | Valor |
| --- | --- |
| Versión presentada | **`v3.0-defensa`** (etiqueta git sobre el commit final de la Parte III) |
| Commit de la versión | El que marca la etiqueta `v3.0-defensa`: `git rev-parse --short "v3.0-defensa^{commit}"` |
| Versión anterior | `87a9e34` (cierre de la Parte II: esquemático, PCB y Gerber) |
| Herramientas | KiCad 10.0, Arduino IDE 2 con el núcleo esp32 de Espressif (o PlatformIO), Python 3.9 o superior con pyserial, NumPy y Matplotlib |

### Trazabilidad con los requerimientos de la Parte I

| Requerimiento de la Parte I | Estado en la versión final | Justificación del cambio |
| --- | --- | --- |
| Alimentación aislada de la red con baterías de 9 V y conversores DC-DC | **Cambiado.** Dos baterías de 9 V dan ±9 V directamente, sin DC-DC | El V3 y los OP07CP funcionan a ±9 V; omitir el DC-DC evita ruido de conmutación. El aislamiento se pierde si el PC enchufado se conecta por USB (ver condiciones de uso) |
| Amplificador de instrumentación con CMRR elevado | **Cumplido** por el amplificador de instrumentación del Muscle Sensor V3 | Los OP07CP solo invierten y escalan una señal ya amplificada y referida a tierra |
| Filtro pasabanda para EMG y filtro elimina-banda de 50 Hz | **Parcial.** El V3 amplifica, rectifica y suaviza; el firmware aplica un pasaaltos digital de ≈ 8 Hz y un pasabajos de ≈ 5 Hz para la envolvente | No hay un notch de 50 Hz dedicado. La interfaz muestra el espectro (FFT), lo que permite verificar si aparece un pico en 50 Hz; queda como mejora |
| Conversión A/D con resolución mínima de 10 bits | **Cumplido.** ADC de 12 bits del ESP32-S3 a 1 kHz | ≈ 0.76 mV por cuenta en el rango 0–3.1 V (≈ 2.2 mV referidos a la salida del sensor) |
| Transmisión por UART/USB y graficado en tiempo real | **Cumplido.** Cada muestra se envía en CSV a 1 kHz por USB serie (500 000 baudios) y `interfaz_emg.py` la grafica | Se agregó el espectro de frecuencia y la detección de fallas |
| Prueba de contracción isométrica: línea base estable en reposo y aumento claro al flexionar | **Retomado** como REQ-1 (en vivo) y REQ-2 (registro) | Ver la [guía de defensa](docs/informes/guia_defensa_parte_III.md) |

### Qué funciona

- **Hardware (diseño):** esquemático y PCB completos en KiCad. El DRC reporta 0 pads sin conectar y 1 advertencia (tramo GND colgante). Gerber y taladros exportados.
- **Firmware** ([emg_esp32s3.ino](firmware/emg_esp32s3/emg_esp32s3.ino), el código usado en la medición): muestreo a 1 kHz en GPIO20 (ADC2_CH9), reconstrucción de la tensión a la salida del sensor (÷ 0.3486), línea base y envolvente con filtros digitales, detección de saturación alta y de falta de señal o saturación baja, y envío de cada muestra en CSV. La adquisición se controla con los comandos `START`, `STOP` e `INFO`.
- **Software** ([interfaz_emg.py](software/interfaz_emg.py), el código usado en la medición): gráfica en tiempo real de la entrada reconstruida y la envolvente (ventana de 2 s), espectro FFT, botones Iniciar / Detener / Guardar ventana CSV, alertas de saturación y falta de señal, y alerta de pérdida de comunicación serie.
- **Documentación:** valores reales de R1–R6 y de U1/U2 (OP07CP) en el [BOM](electronica/outputs/BOM.csv) y en este README. Los archivos de KiCad (esquemático y PCB) se dejaron como en la Parte II, con las resistencias como `R` y los amplificadores con el símbolo LM741, que tiene el mismo pinout DIP-8 que el OP07CP.

### Qué queda pendiente

| Pendiente | Impacto | Acción |
| --- | --- | --- |
| La decisión reposo / contracción no está automatizada | La contracción se reconoce mirando la envolvente en la interfaz; no hay umbral ni indicador en la placa | Mejora: umbral con histéresis calculado en reposo y un LED de estado |
| Sin filtro notch de 50 Hz | Si hay zumbido de red, aparece en la entrada reconstruida y en el espectro | Mejora: filtro digital de 50 Hz o notch analógico |
| La señal entra por GPIO20, que es el D+ del USB nativo | Obliga a usar el conector COM/UART de la placa | Ver [sección 3](#3-firmware) |
| La PCB tiene 3 conexiones en F.Cu (GND, +9V y salida de U2 hacia R5) con 6 vías | En una placa CNC de una cara, estas conexiones deben hacerse con puentes de alambre por el lado de componentes; si se omiten, U2 no se alimenta y la señal no llega al ADC | Soldar los 3 puentes entre los pares de vías (ver [sección 2](#fabricación-cnc)) o rutearlas en B.Cu |
| 2 tramos GND de 0.2 mm cerca de J2 (origen de la advertencia del DRC) | Por debajo de la regla de 0.8 mm; la CNC puede no reproducirlos | Eliminar el tramo colgante o ensancharlo a 0.8 mm y repetir el DRC |
| El archivo de PCB no contiene los 4 agujeros de montaje de 3.2 mm descritos en la Parte II | Fijación mecánica | Agregar 4 huellas `MountingHole_3.2mm_M3` dentro del contorno |
| Falta `Proyecto electronica 1.kicad_pro` en el repositorio | Las reglas de diseño (0.8 mm) no viajan con el proyecto | Subir el `.kicad_pro` del equipo de diseño |
| J4/J5 son tiras de 1×22 (DevKitC-1 de 44 pines), no de 1×19 | Solo una inconsistencia documental de la Parte II | Ya corregido en este README |
| Medición de los requerimientos REQ-1 y REQ-2 | Resultado de validación | Completar en la [guía de defensa](docs/informes/guia_defensa_parte_III.md) y en la bitácora |
| Simplificar la etapa de los OP07CP (un seguidor más el divisor) o integrar un amplificador de instrumentación (INA128, AD620) en la PCB | Menos componentes y dependencia del módulo V3 | Mejora de la siguiente revisión |
| Aislamiento galvánico del USB y supervisión de baterías | Seguridad del usuario | Requisito previo a cualquier uso fuera del banco |

---

## 2. Arquitectura

```mermaid
flowchart LR
    subgraph PER[Persona]
        E[Electrodos de superficie<br/>2 activos + referencia]
    end
    subgraph HW[Hardware - PCB B.Cu]
        S[Advancer Muscle Sensor V3<br/>amplificación diferencial,<br/>rectificación y envolvente]
        U1[U1 OP07CP<br/>inversor x0.485<br/>R1=6.8k, R2=3.3k]
        U2[U2 OP07CP<br/>inversor x1<br/>R3=R4=6.8k]
        D[Divisor R5=2k / R6=5.1k<br/>x0.718]
        B[2 baterías 9 V<br/>+9 V / GND / -9 V]
    end
    subgraph FW[Firmware - ESP32-S3-N16R8]
        ADC[ADC2_CH9 GPIO20<br/>12 bit, 1 kHz]
        P[Reconstrucción ÷0.3486<br/>pasaaltos ≈8 Hz<br/>envolvente ≈5 Hz<br/>detección de fallas]
    end
    subgraph SW[Software - PC]
        M[interfaz_emg.py<br/>señal, envolvente, FFT,<br/>alertas y CSV]
    end
    E --> S -->|SIG 0..+Vs| U1 -->|-0.485 SIG| U2 -->|+0.485 SIG| D -->|J4.4| ADC --> P
    P -->|USB serie 500000, CSV 1 kHz| M
    M -->|START / STOP / INFO| P
    B -.-> S & U1 & U2
```

### Niveles de señal en cada punto

| Punto | Señal | Rango esperado |
| --- | --- | --- |
| Electrodos | EMG de superficie | Decenas de µV a pocos mV, 20–500 Hz |
| J1.4 (SIG del sensor) | Envolvente rectificada y suavizada; ganancia fijada con el trimpot del sensor | 0 a +Vs (≤ ≈ 9 V) |
| U1 pin 6 | −0.485·SIG (ganancia −R2/R1 = −3.3k/6.8k) | 0 a ≈ −4.3 V, dentro de la excursión del OP07CP con ±9 V (≈ ±7 V) |
| U2 pin 6 | +0.485·SIG (ganancia −R4/R3 = −1) | 0 a ≈ +4.3 V |
| J4.4 → GPIO20 | Salida de U2 × R6/(R5+R6) = × 0.718 | 0 a ≈ 3.1 V |
| ADC | 12 bit, atenuación 11 dB, `analogReadMilliVolts()` con calibración de fábrica | 0–3.1 V, ≈ 0.76 mV/LSB |

Ganancia total desde SIG hasta el ADC: 0.485 × 1 × 0.718 = **0.3486**. El firmware divide cada lectura por este valor para informar la tensión a la salida del sensor (`v_entrada_mv`): el tope del ADC (≈ 3.1 V) corresponde a ≈ 8.9 V en SIG, es decir, todo el rango útil del sensor con ±9 V entra en el ADC sin saturar los OP07CP.

### Conexiones de la PCB (extraídas del archivo `.kicad_pcb`)

| Red | Pads |
| --- | --- |
| +9V | J2.1, J1.1, U1.7, U2.7 |
| −9V | J3.2, J1.3, U1.4, U2.4 |
| GND | J2.2, J3.1, J1.2, J1.5, U1.3, U2.3, R6.2, J4.22 (GND del ESP32) |
| SIG | J1.4 → R1 → U1.2 (R2 realimenta U1.6 → U1.2) |
| Etapa 2 | U1.6 → R3 → U2.2 (R4 realimenta U2.6 → U2.2) |
| ADC | U2.6 → R5 → **J4.4** → R6 → GND |

El ESP32-S3 se alimenta solo por USB: los pines 3V3 (J4.1) y 5V (J4.21) no están conectados a la placa. La única unión entre ambos mundos es la tierra común (J4.22) y la señal en J4.4.

### Archivos principales

| Área | Archivo |
| --- | --- |
| Esquemático | [electronica/kicad/Proyecto electronica 1.kicad_sch](electronica/kicad/Proyecto%20electronica%201.kicad_sch) · [PDF](electronica/outputs/schematic.pdf) |
| PCB | [electronica/kicad/Proyecto electronica 1.kicad_pcb](electronica/kicad/Proyecto%20electronica%201.kicad_pcb) · [render](electronica/outputs/pcb_views/Proyecto%20electronica%201.png) · [DRC](electronica/outputs/pcb_views/DRC.rpt) |
| Fabricación | [Gerber](electronica/outputs/gerbers/Proyecto%20electronica%201-B_Cu.zip) · [taladros](electronica/outputs/gerbers/Proyecto%20electronica%201-NPTH.zip) · [BOM](electronica/outputs/BOM.csv) · [modelo 3D](electronica/libraries/Proyecto%20electronica%201.step) |
| Firmware | [emg_esp32s3.ino](firmware/emg_esp32s3/emg_esp32s3.ino) · [platformio.ini](firmware/platformio.ini) |
| Software | [software/interfaz_emg.py](software/interfaz_emg.py) · [requirements.txt](software/requirements.txt) |
| Documentación | [bitácora](docs/bitacora.md) · [informes](docs/informes/) · [guía de defensa Parte III](docs/informes/guia_defensa_parte_III.md) · presentación de la defensa: [PPTX con video](docs/informes/presentacion/defensa_parte_III.pptx) · [PDF](docs/informes/presentacion/defensa_parte_III.pdf) · [video de la medición](docs/informes/registros/req2_video.mp4) · [hojas de datos](docs/datasheets/README.md) |

### Fabricación CNC

- Cobre: ruteo principal en B.Cu, ancho de pista 0.8 mm y separación 0.8 mm (91 tramos de 0.8 mm en B.Cu).
- **Puentes:** 3 conexiones están modeladas en F.Cu entre pares de vías de 2 mm (taladro 0.8 mm). En una placa de una cara se implementan como puentes de alambre por el lado de componentes:

  | Red | Vía A (mm) | Vía B (mm) |
  | --- | --- | --- |
  | GND | (87.63, 162.56) | (107.95, 189.23) |
  | +9V | (99.06, 170.18) | (109.22, 180.34) |
  | Salida U2 → R5 | (110.52, 153.70) | (110.49, 165.10) |

- Orientación al montar: muesca/pin 1 de U1 y U2 según la serigrafía; batería superior en J2 (pin 1 = +9 V, pin 2 = GND) y batería inferior en J3 (pin 1 = GND, pin 2 = −9 V); sensor V3 en J1 con pin 1 = +Vs, 2 = GND, 3 = −Vs, 4 = SIG, 5 = GND; ESP32-S3 en la orientación en que la señal de J4.4 llega a **GPIO20** (la usada en la medición, ver [sección 3](#3-firmware)). En esa orientación J4.22 sigue uniendo la tierra del circuito con un pin GND del ESP32-S3.

### Estructura del repositorio

```
proyecto-electronica/
├── README.md
├── LICENSE
├── docs/
│   ├── bitacora.md
│   ├── datasheets/          índice y enlaces a hojas de datos
│   └── informes/            informes de las Partes I y II, guía de defensa Parte III
├── electronica/
│   ├── kicad/               esquemático y PCB (KiCad 10)
│   ├── libraries/           modelo 3D de la placa (.step)
│   └── outputs/             Gerber, taladros, BOM, PDF del esquemático, DRC y render
├── firmware/
│   ├── platformio.ini
│   └── emg_esp32s3/         sketch usado en la medición (Arduino IDE o PlatformIO)
└── software/
    ├── interfaz_emg.py      interfaz usada en la medición
    └── requirements.txt
```

---

## 3. Firmware

[`firmware/emg_esp32s3/emg_esp32s3.ino`](firmware/emg_esp32s3/emg_esp32s3.ino) es el código que usamos en la medición de EMG.

**El sistema necesita la interfaz de PC para operar.** El ESP32-S3 adquiere, reconstruye la señal, calcula la envolvente y detecta fallas por sí solo, pero empieza a adquirir solo cuando recibe `START` por el puerto serie y no tiene un indicador propio: el resultado y las alertas se ven en [`interfaz_emg.py`](software/interfaz_emg.py). El recorrido de una muestra se describe en la [guía de defensa, sección 5](docs/informes/guia_defensa_parte_III.md#5-recorrido-de-una-muestra).

| Elemento | Detalle |
| --- | --- |
| Placa | ESP32-S3-DevKitC-1 con módulo ESP32-S3-WROOM-1 **N16R8** (16 MB flash, 8 MB PSRAM octal), 2 × 22 pines |
| Entrada | GPIO20 = ADC2_CH9 (J4.4). ADC2 funciona porque el firmware no usa Wi-Fi |
| Conexión al PC | Conector **COM/UART** de la placa (puente USB-serie), 500 000 baudios. No usar el conector USB nativo: GPIO20 es su línea D+ |
| Muestreo | 1 kHz (Nyquist 500 Hz), planificado con `micros()`; si se atrasa más de 5 periodos, se resincroniza |
| Dependencias | Solo el núcleo Arduino-ESP32 de Espressif. Sin bibliotecas externas |
| Configuración | Constantes al inicio del archivo: pin, baudios, `FS_HZ`, `GANANCIA_PCB` y umbrales de falla |

### Procesamiento de cada muestra

| Paso | Función | Detalle |
| --- | --- | --- |
| 1. Adquisición | `adquirirMuestraADC()` | `analogReadMilliVolts(GPIO20)`: 12 bits, atenuación 11 dB, calibración de fábrica |
| 2. Reconstrucción | `procesarYEnviarMuestra()` | `v_entrada = v_adc / 0.3486`: tensión a la salida SIG del sensor |
| 3. Línea base | `procesarYEnviarMuestra()` | Media exponencial con α = 0.05, equivalente a un pasabajos de ≈ 8 Hz; restarla actúa como pasaaltos y elimina el nivel de continua y la deriva |
| 4. Envolvente | `procesarYEnviarMuestra()` | Rectificación (`fabs`) y media exponencial con α = 0.03, un pasabajos de ≈ 5 Hz |
| 5. Fallas | `detectarFalla()` | Saturación alta si v_adc ≥ 3050 mV; falta de señal o saturación baja si v_adc ≤ 20 mV durante 200 ms seguidos |
| 6. Envío | `Serial.printf()` | Una línea CSV por muestra |

### Inicialización

Al encender, `setup()` abre el puerto serie a 500 000 baudios, configura el ADC (12 bits, atenuación 11 dB en GPIO20) y envía `#INFO` con la frecuencia de muestreo, el pin, la resolución, la ganancia y el estado (`DETENIDO`). La placa queda esperando comandos. Con `START` reinicia el tiempo y los contadores, toma la primera lectura como línea base y empieza a muestrear; con `STOP` se detiene.

### Compilar y cargar con Arduino IDE 2

1. En *Archivo > Preferencias > URLs adicionales del gestor de placas*, agregar `https://espressif.github.io/arduino-esp32/package_esp32_index.json`.
2. En *Herramientas > Placa > Gestor de placas*, instalar **esp32 de Espressif Systems**.
3. Abrir `firmware/emg_esp32s3/emg_esp32s3.ino`.
4. Configurar en *Herramientas*:
   - Placa: **ESP32S3 Dev Module**
   - Flash Size: **16MB (128Mb)**, Flash Mode: **QIO 80MHz**
   - PSRAM: **OPI PSRAM**
   - USB CDC On Boot: **Disabled** (se usa el conector COM/UART)
5. Conectar la placa por el conector COM/UART, elegir el puerto y presionar **Subir**. Si la carga no inicia: mantener BOOT, pulsar RST y soltar BOOT.
6. Opcional: abrir el Monitor Serie a 500 000 baudios con fin de línea *Nueva línea*, enviar `INFO` y confirmar la respuesta `#INFO,...`. Cerrar el Monitor Serie antes de abrir la interfaz.

### Compilar y cargar con PlatformIO

```bash
cd firmware
```

```bash
pio run -t upload
```

```bash
pio device monitor
```

### Protocolo serie

Comandos (texto terminado en salto de línea, sin distinguir mayúsculas):

| Comando | Respuesta |
| --- | --- |
| `START` | `#ACK,START` y comienza el envío de datos |
| `STOP` | `#ACK,STOP` y se detiene la adquisición |
| `INFO` | `#INFO,FS_HZ=1000,PIN=GPIO20,RES_BITS=12,GANANCIA_PCB=0.3486,ESTADO=...` |

Durante la adquisición se envía una línea por muestra (1000 líneas por segundo, ≈ 28 kB/s, cerca del 55 % de la capacidad del enlace a 500 000 baudios):

```
tiempo_ms,v_adc_mv,v_entrada_mv,envolvente_mv,estado
1532,812,2329.3,145.8,0
```

| Campo | Significado |
| --- | --- |
| `tiempo_ms` | Milisegundos desde `START` |
| `v_adc_mv` | Tensión medida en el pin del ADC (mV) |
| `v_entrada_mv` | Tensión reconstruida a la salida SIG del sensor (`v_adc_mv / 0.3486`) |
| `envolvente_mv` | Envolvente de la señal sin línea base (mV referidos a SIG) |
| `estado` | 0 OK, 1 saturación alta (≥ 3.05 V en el ADC), 2 sin señal o saturación baja (≤ 20 mV durante 200 ms) |

---

## 4. Software

[`software/interfaz_emg.py`](software/interfaz_emg.py) es la interfaz que usamos en la medición. Abre el puerto serie, envía `START` y `STOP`, grafica en tiempo real y permite guardar la ventana visible en CSV.

| Elemento | Detalle |
| --- | --- |
| Requisitos | Python 3.9 o superior, `pyserial`, `numpy` y `matplotlib` |
| Conexión | Puerto fijo en la constante `PUERTO` (por defecto `COM8`); cambiarlo al puerto de la placa antes de ejecutar. 500 000 baudios |
| Gráfica superior | Entrada reconstruida y envolvente (mV) en una ventana móvil de 2 s |
| Gráfica inferior | Espectro de la ventana actual (FFT con ventana de Hann, sin componente continua), de 0 a 500 Hz |
| Estado | Texto en la parte superior: `OK`, `SATURACION ALTA`, `SIN SENAL / SATURACION BAJA` y la tensión actual en el ADC |
| Robustez | Descarta líneas incompletas o con valores no numéricos; si no llegan datos durante 1 s mientras adquiere, muestra `PERDIDA DE COMUNICACION SERIAL` |
| Registro | El botón *Guardar ventana CSV* guarda las últimas 2000 muestras (2 s) en `registro_emg_AAAAMMDD_HHMMSS.csv`, en la carpeta desde donde se ejecuta |

```bash
pip install -r software/requirements.txt
```

```bash
python software/interfaz_emg.py
```

Botones: **Iniciar** envía `START` y limpia los datos, **Detener** envía `STOP` y **Guardar ventana CSV** exporta la ventana visible. Al cerrar la ventana se envía `STOP` y se cierra el puerto. Cerrar el Monitor Serie del Arduino IDE antes de ejecutar la interfaz: el puerto no se puede abrir dos veces. En Linux, el puerto tiene la forma `/dev/ttyUSB0` y el usuario debe pertenecer al grupo `dialout`.

---

## 5. Comprobación inicial

Hacer las pruebas en este orden. El computador debe estar **desconectado de la red eléctrica** (funcionando con su batería) mientras haya electrodos sobre una persona.

| Paso | Acción | Resultado esperado |
| --- | --- | --- |
| 1 | Sin baterías ni electrodos, conectar solo el USB (conector COM/UART), ejecutar la interfaz y presionar **Iniciar** | Mensaje `#INFO` en la consola; en la interfaz, tras 200 ms, `ALERTA: SIN SENAL / SATURACION BAJA`. Confirma que el firmware corre, que el enlace funciona y que detecta la falta de señal |
| 2 | Presionar **Detener** y desconectar el USB. Conectar las baterías y medir con multímetro respecto de GND (J1.2) | J1.1 ≈ +9 V y J1.3 ≈ −9 V. Con el sensor sin electrodos, J4.4 cercano a 0 V y nunca negativo por debajo de −0.3 V |
| 3 | Limpiar la piel con alcohol. Colocar 2 electrodos sobre el vientre del bíceps (≈ 2–3 cm entre sí, en la dirección de las fibras) y la referencia sobre el codo | Electrodos firmes, cables sin tensión |
| 4 | Con el brazo relajado, conectar el USB, ejecutar la interfaz y presionar **Iniciar** | Estado `OK`; la entrada reconstruida y la envolvente quedan bajas y estables |
| 5 | Contraer el bíceps 2 s y relajar | La entrada reconstruida y la envolvente suben durante la contracción y vuelven a la línea base al relajar |
| 6 | Presionar **Guardar ventana CSV** durante una contracción | Se crea `registro_emg_*.csv` con 2000 muestras y el mensaje `Guardado: ...` |

### Diagnóstico de fallas

| Mensaje en la interfaz | Causa probable | Acción |
| --- | --- | --- |
| `SIN SENAL / SATURACION BAJA` | Baterías descargadas o desconectadas, sensor fuera de J1, puente de la salida de U2 no instalado o electrodos sueltos | Medir ±9 V, revisar J1, los 3 puentes y los electrodos |
| `SATURACION ALTA` | Ganancia del sensor demasiado alta o artefacto de movimiento | Bajar el trimpot de ganancia del V3 |
| `PERDIDA DE COMUNICACION SERIAL` | Cable USB, puerto equivocado o ESP32 reiniciado | Revisar el cable y la constante `PUERTO`; cerrar y volver a abrir la interfaz |
| La interfaz no abre el puerto | Puerto ocupado (Monitor Serie abierto) o nombre de puerto incorrecto | Cerrar el Monitor Serie y corregir `PUERTO` |

---

## Condiciones de uso con personas

- Uso exclusivo en banco de pruebas, sobre voluntarios del equipo, con supervisión y por periodos breves.
- La alimentación por baterías aísla la etapa analógica de la red, **pero el USB une la tierra del circuito (y por lo tanto el electrodo de referencia) con la tierra del computador**. Si el computador está enchufado, deja de haber aislamiento. Usar el portátil con batería o un aislador USB (por ejemplo ADuM3160/ADuM4160).
- No usar en personas con marcapasos u otros implantes activos, sobre piel lesionada, ni cerca del tórax.
- No conectar ni desconectar baterías o el USB con los electrodos puestos.
- Antes de cualquier uso fuera del banco harían falta: aislamiento galvánico certificado (IEC 60601-1), medición de corrientes de fuga, protección de entrada contra descargas electrostáticas, protección contra polaridad invertida de baterías, supervisión de su tensión y un amplificador de instrumentación de bajo ruido.

## Referencias

- [Sensor EMG tutorial completo, UNIT Electronics](https://blog.uelectronics.com/electronica/sensor-emg-tutorial-completo/)
- [DIY Muscle Sensor / EMG Circuit for a Microcontroller, Instructables](https://www.instructables.com/Muscle-EMG-Sensor-for-a-Microcontroller/)
- [BioAmp EXG Pill, Upside Down Labs](https://github.com/upsidedownlabs/BioAmp-EXG-Pill)
- [SHIELD-EKG-EMG, OLIMEX](https://www.olimex.com/Products/Duino/Shields/SHIELD-EKG-EMG/open-source-hardware)
- [Hojas de datos de los componentes](docs/datasheets/README.md)

## Licencia

Código y documentación bajo licencia MIT ([LICENSE](LICENSE)).
