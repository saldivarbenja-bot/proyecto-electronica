# Sistema de adquisición y acondicionamiento de señales EMG

**Proyecto de integración · Electrónica para Ingeniería Biomédica**
Ingeniería Civil en Biomedicina · Universidad del Desarrollo

| | |
| --- | --- |
| Curso | Electrónica para Ingeniería Biomédica, Sección 1 |
| Equipo | Grupo 5 |
| Entrega | Parte III: Defensa final del proyecto |
| Versión presentada | `v3.0-defensa` |
| Repositorio | <https://github.com/saldivarbenja-bot/proyecto-electronica> |

| Integrante | Responsabilidad principal |
| --- | --- |
| Marcelo de la Fuente | Firmware, procesamiento de datos y software de visualización |
| Benjamín Saldivar | Diseño de la circuitería analógica, PCB y coordinación |
| Manuel Sepúlveda | Montaje, pruebas de continuidad, electrodos y seguridad eléctrica |

> **Aviso.** Este sistema es un prototipo académico de banco de pruebas. No es un dispositivo médico y no debe utilizarse con fines de diagnóstico ni de tratamiento. Antes de usarlo con personas, se deben leer las [condiciones de uso](#7-condiciones-de-uso-con-personas).

---

## Índice

0. [Descripción del proyecto](#0-descripción-del-proyecto)
1. [Estado y versión](#1-estado-y-versión)
2. [Arquitectura](#2-arquitectura)
3. [Firmware](#3-firmware)
4. [Software](#4-software)
5. [Comprobación inicial](#5-comprobación-inicial)
6. [Validación](#6-validación)
7. [Condiciones de uso con personas](#7-condiciones-de-uso-con-personas)
8. [Estructura del repositorio](#8-estructura-del-repositorio)
9. [Referencias](#9-referencias)
10. [Licencia](#10-licencia)

Los apartados 1 a 5 corresponden a los contenidos obligatorios del README definidos en la pauta de la Parte III.

---

## 0. Descripción del proyecto

### 0.1 Objetivo

Captar la actividad eléctrica del bíceps mediante electrodos de superficie, acondicionarla con una etapa analógica alimentada por baterías, digitalizarla a 1 kHz en un microcontrolador ESP32-S3 y presentarla en tiempo real en una interfaz de computador, junto con su envolvente, su espectro y las alertas de falla de la adquisición.

### 0.2 Antecedentes

| Etapa | Desarrollo |
| --- | --- |
| Parte I | Etapa netamente investigativa: revisión de proyectos de EMG con microcontrolador relacionados con la temática, que sirvieron de base para construir la PCB. Propuesta inicial con Arduino Uno y señal de prueba simulada |
| Parte II | Diseño electrónico: reemplazo de la señal simulada por electrodos reales y del Arduino Uno por un ESP32-S3-N16R8; esquemático y PCB de una cara en KiCad para fresado CNC |
| Parte III | Integración de la electrónica, el firmware y el software, validación con dos requerimientos verificables y defensa final |

### 0.3 Alcance

| Dentro del alcance | Fuera del alcance |
| --- | --- |
| Captación del bíceps con electrodos de superficie | Diagnóstico clínico |
| Etapa analógica alimentada por baterías (±9 V) | Medición de fuerza muscular |
| Digitalización a 1 kHz con un ADC de 12 bits | Detección automática de la contracción |
| Envolvente y detección de fallas en el microcontrolador | Uso fuera de un banco de pruebas supervisado |
| Gráfica, espectro y registro CSV en el computador | |

---

## 1. Estado y versión

### 1.1 Versión presentada

| Campo | Valor |
| --- | --- |
| Etiqueta | **`v3.0-defensa`** |
| Commit | El que marca la etiqueta: `git rev-parse --short "v3.0-defensa^{commit}"` |
| Versión anterior | `87a9e34`, cierre de la Parte II (esquemático, PCB y archivos Gerber) |
| Firmware | [`firmware/emg_esp32s3/emg_esp32s3.ino`](firmware/emg_esp32s3/emg_esp32s3.ino), código utilizado en la medición |
| Software | [`software/interfaz_emg.py`](software/interfaz_emg.py), interfaz utilizada en la medición |

### 1.2 Funcionalidades disponibles

| Área | Estado |
| --- | --- |
| Hardware | Esquemático y PCB completos en KiCad. El DRC reporta 0 pads sin conectar y 1 advertencia (tramo GND colgante). Archivos Gerber y de taladrado exportados |
| Firmware | Muestreo a 1 kHz en GPIO20 (ADC2_CH9), reconstrucción de la tensión a la salida del sensor (÷ 0.3486), línea base y envolvente mediante filtros digitales, detección de saturación alta y de falta de señal, y envío de cada muestra en formato CSV. La adquisición se controla con los comandos `START`, `STOP` e `INFO` |
| Software | Gráfica en tiempo real de la entrada reconstruida y de la envolvente (ventana de 2 s), espectro FFT, controles de inicio, detención y guardado en CSV, alertas de saturación y de falta de señal, y alerta de pérdida de comunicación serie |
| Documentación | Valores reales de R1–R6 y de U1/U2 (OP07CP) en el [BOM](electronica/outputs/BOM.csv) y en este documento. Los archivos de KiCad se conservan como en la Parte II: resistencias con valor genérico `R` y amplificadores con el símbolo LM741, cuyo pinout DIP-8 es idéntico al del OP07CP |

**Funcionamiento con aplicación externa.** El sistema requiere la interfaz de computador para operar. El ESP32-S3 realiza la adquisición, la reconstrucción, el filtrado y la detección de fallas, pero inicia la adquisición solo al recibir el comando `START` y no dispone de un indicador propio; los resultados y las alertas se observan en `interfaz_emg.py`.

### 1.3 Trabajo pendiente

| Pendiente | Impacto | Acción propuesta |
| --- | --- | --- |
| Registro de los resultados de REQ-1 y REQ-2 | Completa la evidencia de validación | Registrar los valores en la [guía de defensa](docs/informes/Parte_III_Guia_de_defensa.md) y en la [bitácora](docs/bitacora.md) |
| Decisión reposo / contracción no automatizada | La contracción se identifica observando la envolvente | Umbral con histéresis calculado en reposo e indicador LED |
| Ausencia de filtro notch de 50 Hz | La interferencia de red aparece en la señal y en el espectro | Filtro digital de 50 Hz o notch analógico |
| Señal en GPIO20, línea D+ del USB nativo | Obliga a usar el conector COM/UART | Trasladar la señal a un pin de ADC1 (GPIO1–GPIO10) |
| 3 conexiones modeladas en F.Cu (GND, +9 V y salida de U2) con 6 vías | En una placa de una cara requieren puentes de alambre | Soldar los puentes indicados en la [sección 2.4](#24-fabricación-y-montaje) o rutearlas en B.Cu |
| 2 tramos GND de 0.2 mm cerca de J2 | Bajo la regla de 0.8 mm; origen de la advertencia del DRC | Eliminar o ensanchar a 0.8 mm y repetir el DRC |
| Sin agujeros de montaje de 3.2 mm en el archivo de PCB | Fijación mecánica | Agregar 4 huellas `MountingHole_3.2mm_M3` |
| Falta `Proyecto electronica 1.kicad_pro` | Las reglas de diseño no acompañan al proyecto | Incorporar el archivo de proyecto de KiCad |
| Protección de la entrada del ADC | Ante una falla de U2, J4.4 podría alcanzar ≈ 5 V | Diodo Schottky o zener de 3.3 V en J4.4 |
| Aislamiento galvánico del USB y supervisión de baterías | Seguridad del usuario | Requisito previo a cualquier uso fuera del banco |

### 1.4 Trazabilidad con los requerimientos de la Parte I

| Requerimiento de la Parte I | Estado | Justificación |
| --- | --- | --- |
| Alimentación aislada de la red con baterías de 9 V y conversores DC-DC | **Modificado.** Dos baterías de 9 V entregan ±9 V directamente | El sensor y los OP07CP operan a ±9 V; prescindir del DC-DC evita ruido de conmutación. El aislamiento se pierde si el computador conectado por USB está enchufado a la red |
| Amplificador de instrumentación con CMRR elevado | **Cumplido** por el Muscle Sensor V3 | Los OP07CP solo invierten y escalan una señal ya amplificada y referida a tierra |
| Filtro pasabanda y filtro elimina-banda de 50 Hz | **Parcial** | El sensor amplifica, rectifica y suaviza; el firmware aplica un pasaaltos de ≈ 8 Hz y un pasabajos de ≈ 5 Hz. No hay notch de 50 Hz; el espectro permite verificar la interferencia |
| Conversión A/D de al menos 10 bits | **Cumplido.** ADC de 12 bits a 1 kHz | ≈ 0.76 mV por cuenta en 0–3.1 V (≈ 2.2 mV referidos al sensor) |
| Transmisión UART/USB y gráfica en tiempo real | **Cumplido** | Cada muestra se envía en CSV a 500 000 baudios y se grafica en `interfaz_emg.py`; se añadieron el espectro y las alertas |
| Prueba de contracción isométrica | **Retomado** como REQ-1 y REQ-2 | Ver la [sección 6](#6-validación) |

---

## 2. Arquitectura

### 2.1 Diagrama de bloques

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

### 2.2 Niveles de señal

| Punto | Señal | Rango esperado |
| --- | --- | --- |
| Electrodos | EMG de superficie | Decenas de µV a pocos mV, 20–500 Hz |
| J1.4 (SIG del sensor) | Envolvente rectificada y suavizada; ganancia ajustada con el trimpot del sensor | 0 a +Vs (≤ ≈ 9 V) |
| U1, pin 6 | −0.485·SIG (ganancia −R2/R1 = −3.3k/6.8k) | 0 a ≈ −4.3 V, dentro de la excursión del OP07CP con ±9 V (≈ ±7 V) |
| U2, pin 6 | +0.485·SIG (ganancia −R4/R3 = −1) | 0 a ≈ +4.3 V |
| J4.4 → GPIO20 | Salida de U2 × R6/(R5+R6) = × 0.718 | 0 a ≈ 3.1 V |
| ADC | 12 bits, atenuación 11 dB, `analogReadMilliVolts()` con calibración de fábrica | 0–3.1 V, ≈ 0.76 mV/LSB |

La ganancia total desde SIG hasta el ADC es 0.485 × 1 × 0.718 = **0.3486**. El firmware divide cada lectura por este valor para expresar la tensión a la salida del sensor (`v_entrada_mv`). El tope del ADC (≈ 3.1 V) corresponde a ≈ 8.9 V en SIG, de modo que todo el rango útil del sensor con ±9 V ingresa al ADC sin saturar los OP07CP.

### 2.3 Conexiones de la PCB

Conexiones extraídas del archivo `.kicad_pcb`:

| Red | Pads |
| --- | --- |
| +9V | J2.1, J1.1, U1.7, U2.7 |
| −9V | J3.2, J1.3, U1.4, U2.4 |
| GND | J2.2, J3.1, J1.2, J1.5, U1.3, U2.3, R6.2, J4.22 (GND del ESP32) |
| SIG | J1.4 → R1 → U1.2 (R2 realimenta U1.6 → U1.2) |
| Etapa 2 | U1.6 → R3 → U2.2 (R4 realimenta U2.6 → U2.2) |
| ADC | U2.6 → R5 → **J4.4** → R6 → GND |

El ESP32-S3 se alimenta únicamente por USB: los pines 3V3 (J4.1) y 5V (J4.21) no están conectados a la placa. La etapa analógica y el microcontrolador comparten solo la tierra (J4.22) y la señal (J4.4).

### 2.4 Fabricación y montaje

- **Cobre:** ruteo principal en B.Cu, con ancho de pista y separación de 0.8 mm (91 tramos de 0.8 mm en B.Cu).
- **Puentes:** 3 conexiones están modeladas en F.Cu entre pares de vías de 2 mm (taladro de 0.8 mm). En una placa de una cara se implementan como puentes de alambre por el lado de componentes:

  | Red | Vía A (mm) | Vía B (mm) |
  | --- | --- | --- |
  | GND | (87.63, 162.56) | (107.95, 189.23) |
  | +9V | (99.06, 170.18) | (109.22, 180.34) |
  | Salida U2 → R5 | (110.52, 153.70) | (110.49, 165.10) |

- **Orientación de los componentes:**
  - U1 y U2: muesca o pin 1 según la serigrafía.
  - Baterías: superior en J2 (pin 1 = +9 V, pin 2 = GND) e inferior en J3 (pin 1 = GND, pin 2 = −9 V).
  - Sensor V3 en J1: pin 1 = +Vs, 2 = GND, 3 = −Vs, 4 = SIG, 5 = GND.
  - ESP32-S3: en la orientación en que la señal de J4.4 llega a **GPIO20**, utilizada en la medición. En esa orientación J4.22 une la tierra del circuito con un pin GND del ESP32-S3.

### 2.5 Archivos principales

| Área | Archivos |
| --- | --- |
| Esquemático | [`Proyecto electronica 1.kicad_sch`](electronica/kicad/Proyecto%20electronica%201.kicad_sch) · [PDF](electronica/outputs/schematic.pdf) |
| PCB | [`Proyecto electronica 1.kicad_pcb`](electronica/kicad/Proyecto%20electronica%201.kicad_pcb) · [vista](electronica/outputs/pcb_views/Proyecto%20electronica%201.png) · [informe DRC](electronica/outputs/pcb_views/DRC.rpt) |
| Fabricación | [Gerber B.Cu](electronica/outputs/gerbers/Proyecto%20electronica%201-B_Cu.zip) · [taladros](electronica/outputs/gerbers/Proyecto%20electronica%201-NPTH.zip) · [BOM](electronica/outputs/BOM.csv) · [modelo 3D](electronica/libraries/Proyecto%20electronica%201.step) |
| Firmware | [`emg_esp32s3.ino`](firmware/emg_esp32s3/emg_esp32s3.ino) · [`platformio.ini`](firmware/platformio.ini) |
| Software | [`interfaz_emg.py`](software/interfaz_emg.py) · [`requirements.txt`](software/requirements.txt) |
| Documentación | [Índice de informes](docs/informes/README.md) · [bitácora](docs/bitacora.md) · [hojas de datos](docs/datasheets/README.md) |

---

## 3. Firmware

### 3.1 Placa, herramientas y dependencias

| Elemento | Detalle |
| --- | --- |
| Placa | ESP32-S3-DevKitC-1 con módulo ESP32-S3-WROOM-1 **N16R8** (16 MB de flash, 8 MB de PSRAM octal), 2 × 22 pines |
| Entorno | Arduino IDE 2 con el núcleo **esp32 de Espressif Systems**, o PlatformIO (`espressif32@6.9.0`) |
| Dependencias | Únicamente el núcleo Arduino-ESP32; no se utilizan bibliotecas externas |
| Programa | [`firmware/emg_esp32s3/emg_esp32s3.ino`](firmware/emg_esp32s3/emg_esp32s3.ino) |

### 3.2 Configuración

| Parámetro | Valor | Ubicación |
| --- | --- | --- |
| Pin de entrada | `PIN_EMG = 20` (GPIO20 = ADC2_CH9, J4.4). ADC2 opera porque el firmware no usa Wi-Fi | Constantes al inicio del programa |
| Velocidad serie | `BAUDIOS = 500000` | |
| Frecuencia de muestreo | `FS_HZ = 1000` (Nyquist 500 Hz) | |
| Ganancia de la PCB | `GANANCIA_PCB = 0.3486` | |
| Umbrales de falla | Saturación alta ≥ 3050 mV; falta de señal ≤ 20 mV durante 200 muestras | |
| Conexión al computador | Conector **COM/UART** de la placa (puente USB-serie). No debe usarse el conector USB nativo, porque GPIO20 es su línea D+ | Hardware |

### 3.3 Compilación y carga

**Arduino IDE 2**

1. En *Archivo > Preferencias > URLs adicionales del gestor de placas*, agregar `https://espressif.github.io/arduino-esp32/package_esp32_index.json`.
2. En *Herramientas > Placa > Gestor de placas*, instalar **esp32 de Espressif Systems**.
3. Abrir `firmware/emg_esp32s3/emg_esp32s3.ino`.
4. Configurar en *Herramientas*:
   - Placa: **ESP32S3 Dev Module**
   - Flash Size: **16MB (128Mb)**; Flash Mode: **QIO 80MHz**
   - PSRAM: **OPI PSRAM**
   - USB CDC On Boot: **Disabled**
5. Conectar la placa por el conector COM/UART, seleccionar el puerto y presionar **Subir**. Si la carga no se inicia, mantener presionado BOOT, pulsar RST y soltar BOOT.
6. Opcionalmente, abrir el Monitor Serie a 500 000 baudios con fin de línea *Nueva línea*, enviar `INFO` y verificar la respuesta `#INFO,...`. El Monitor Serie debe cerrarse antes de ejecutar la interfaz.

**PlatformIO**

```bash
cd firmware
```

```bash
pio run -t upload
```

```bash
pio device monitor
```

### 3.4 Inicialización y funcionamiento

Al energizarse, `setup()` abre el puerto serie a 500 000 baudios, configura el ADC (12 bits, atenuación de 11 dB en GPIO20) y envía `#INFO` con la frecuencia de muestreo, el pin, la resolución, la ganancia y el estado (`DETENIDO`). La placa queda a la espera de comandos. Con `START` reinicia el tiempo y los contadores, toma la primera lectura como línea base e inicia el muestreo; con `STOP` se detiene.

| Paso | Función | Descripción |
| --- | --- | --- |
| 1. Adquisición | `adquirirMuestraADC()` | `analogReadMilliVolts(GPIO20)`: 12 bits, atenuación de 11 dB, calibración de fábrica |
| 2. Reconstrucción | `procesarYEnviarMuestra()` | `v_entrada = v_adc / 0.3486`: tensión a la salida SIG del sensor |
| 3. Línea base | `procesarYEnviarMuestra()` | Media exponencial con α = 0.05 (pasabajos de ≈ 8 Hz); su resta actúa como pasaaltos y elimina el nivel de continua y la deriva |
| 4. Envolvente | `procesarYEnviarMuestra()` | Rectificación (`fabs`) y media exponencial con α = 0.03 (pasabajos de ≈ 5 Hz) |
| 5. Fallas | `detectarFalla()` | Saturación alta si v_adc ≥ 3050 mV; falta de señal o saturación baja si v_adc ≤ 20 mV durante 200 ms consecutivos |
| 6. Envío | `Serial.printf()` | Una línea CSV por muestra |

El muestreo se planifica con `micros()`; si el lazo se atrasa más de 5 periodos, el planificador se resincroniza. El recorrido completo de una muestra se documenta en la [guía de defensa, sección 5](docs/informes/Parte_III_Guia_de_defensa.md#5-recorrido-de-una-muestra).

### 3.5 Protocolo de comunicación

Comandos de texto terminados en salto de línea, sin distinción de mayúsculas:

| Comando | Respuesta |
| --- | --- |
| `START` | `#ACK,START` e inicio del envío de datos |
| `STOP` | `#ACK,STOP` y detención de la adquisición |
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
| `estado` | 0: normal; 1: saturación alta (≥ 3.05 V en el ADC); 2: falta de señal o saturación baja (≤ 20 mV durante 200 ms) |

---

## 4. Software

### 4.1 Dependencias

| Elemento | Detalle |
| --- | --- |
| Programa | [`software/interfaz_emg.py`](software/interfaz_emg.py) |
| Intérprete | Python 3.9 o superior |
| Bibliotecas | `pyserial`, `numpy` y `matplotlib` ([`requirements.txt`](software/requirements.txt)) |

```bash
pip install -r software/requirements.txt
```

### 4.2 Configuración

| Parámetro | Valor |
| --- | --- |
| `PUERTO` | Puerto serie de la placa; por defecto `COM8`. Debe ajustarse antes de ejecutar (en Linux, `/dev/ttyUSB0` u otro equivalente) |
| `BAUDIOS` | 500 000, igual que el firmware |
| `VENTANA_SEG` | 2 s de señal visibles (2000 muestras) |

### 4.3 Ejecución

```bash
python software/interfaz_emg.py
```

### 4.4 Conexión con el dispositivo

La interfaz abre el puerto serie, vacía el búfer y envía `INFO`. El botón **Iniciar** envía `START` y reinicia los datos; **Detener** envía `STOP`; **Guardar ventana CSV** exporta la ventana visible. Al cerrar la ventana se envía `STOP` y se cierra el puerto. El Monitor Serie del Arduino IDE debe estar cerrado, porque el puerto no admite dos conexiones simultáneas. En Linux, el usuario debe pertenecer al grupo `dialout`.

| Función | Descripción |
| --- | --- |
| Gráfica superior | Entrada reconstruida y envolvente (mV) en una ventana móvil de 2 s |
| Gráfica inferior | Espectro de la ventana actual (FFT con ventana de Hann, sin componente continua), de 0 a 500 Hz |
| Estado | `OK`, `SATURACION ALTA` o `SIN SENAL / SATURACION BAJA`, junto con la tensión actual en el ADC |
| Robustez | Se descartan las líneas incompletas o con valores no numéricos; si no se reciben datos durante 1 s mientras se adquiere, se muestra `PERDIDA DE COMUNICACION SERIAL` |
| Registro | Las últimas 2000 muestras se guardan en `registro_emg_AAAAMMDD_HHMMSS.csv`, en la carpeta de ejecución |

---

## 5. Comprobación inicial

### 5.1 Procedimiento

Las pruebas deben realizarse en el orden indicado. Mientras haya electrodos sobre una persona, el computador debe estar **desconectado de la red eléctrica** y funcionar con su batería.

| Paso | Acción | Resultado esperado |
| --- | --- | --- |
| 1 | Sin baterías ni electrodos, conectar solo el USB (conector COM/UART), ejecutar la interfaz y presionar **Iniciar** | Mensaje `#INFO` en la consola y, tras 200 ms, `ALERTA: SIN SENAL / SATURACION BAJA` en la interfaz. Confirma que el firmware se ejecuta, que el enlace funciona y que se detecta la falta de señal |
| 2 | Presionar **Detener** y desconectar el USB. Conectar las baterías y medir con multímetro respecto de GND (J1.2) | J1.1 ≈ +9 V y J1.3 ≈ −9 V. Con el sensor sin electrodos, J4.4 cercano a 0 V y nunca inferior a −0.3 V |
| 3 | Limpiar la piel con alcohol. Colocar 2 electrodos sobre el vientre del bíceps (≈ 2–3 cm entre sí, en la dirección de las fibras) y el de referencia sobre el codo | Electrodos firmes y cables sin tensión |
| 4 | Con el brazo relajado, conectar el USB, ejecutar la interfaz y presionar **Iniciar** | Estado `OK`; la entrada reconstruida y la envolvente permanecen bajas y estables |
| 5 | Contraer el bíceps durante 2 s y relajar | La entrada reconstruida y la envolvente aumentan durante la contracción y vuelven a la línea base al relajar |
| 6 | Presionar **Guardar ventana CSV** durante una contracción | Se crea `registro_emg_*.csv` con 2000 muestras y aparece el mensaje `Guardado: ...` |

### 5.2 Diagnóstico de fallas

| Mensaje en la interfaz | Causa probable | Acción |
| --- | --- | --- |
| `SIN SENAL / SATURACION BAJA` | Baterías descargadas o desconectadas, sensor fuera de J1, puente de la salida de U2 sin instalar o electrodos sueltos | Medir ±9 V y revisar J1, los 3 puentes y los electrodos |
| `SATURACION ALTA` | Ganancia del sensor excesiva o artefacto de movimiento | Reducir la ganancia con el trimpot del sensor |
| `PERDIDA DE COMUNICACION SERIAL` | Cable USB, puerto incorrecto o reinicio del ESP32 | Revisar el cable y la constante `PUERTO`; cerrar y volver a abrir la interfaz |
| La interfaz no abre el puerto | Puerto ocupado por el Monitor Serie o nombre de puerto incorrecto | Cerrar el Monitor Serie y corregir `PUERTO` |

---

## 6. Validación

Se seleccionaron dos requerimientos verificables, derivados de la prueba de contracción isométrica de la Parte I. El detalle de cada prueba (criterio, procedimiento, referencia, resultado y cumplimiento) se encuentra en la [guía de defensa, sección 3](docs/informes/Parte_III_Guia_de_defensa.md#3-requerimientos-verificables).

| Requerimiento | Modalidad | Criterio de aceptación | Referencia |
| --- | --- | --- | --- |
| REQ-1. Respuesta a la contracción voluntaria | En vivo | 5 de 5 contracciones visibles en la envolvente (≥ 3 veces el nivel de reposo) y ningún aumento equivalente durante 10 s de reposo | Órdenes del operador y video sincronizado |
| REQ-2. Relación activación/reposo | Registro previo | Envolvente media en contracción ≥ 10 veces la envolvente media en reposo (≥ 20 dB) | Ventanas CSV guardadas por la interfaz y [video de la medición](docs/informes/registros/Parte_III_Video_medicion_EMG.mp4) |

---

## 7. Condiciones de uso con personas

- Uso exclusivo en banco de pruebas, sobre voluntarios del equipo, con supervisión y durante periodos breves.
- La alimentación por baterías aísla la etapa analógica de la red; sin embargo, **el USB une la tierra del circuito, y con ella el electrodo de referencia, con la tierra del computador**. Si el computador está conectado a la red, se pierde el aislamiento. Se debe utilizar el portátil con batería o un aislador USB (por ejemplo, ADuM3160/ADuM4160).
- No se debe utilizar en personas con marcapasos u otros implantes activos, sobre piel lesionada ni cerca del tórax.
- No se deben conectar ni desconectar las baterías o el USB con los electrodos colocados.
- Antes de cualquier uso fuera del banco se requieren: aislamiento galvánico certificado (IEC 60601-1), medición de corrientes de fuga, protección de entrada contra descargas electrostáticas, protección contra polaridad invertida de las baterías y supervisión de su tensión.

---

## 8. Estructura del repositorio

La estructura corresponde a la establecida en la Parte II.

```
proyecto-electronica/
├── README.md
├── LICENSE
├── docs/
│   ├── datasheets/          índice y enlaces a las hojas de datos
│   ├── bitacora.md          registro cronológico de decisiones y pruebas
│   └── informes/            informes de las Partes I y II, guía y presentación de la Parte III, registros
├── electronica/
│   ├── kicad/               esquemático y PCB (KiCad 10)
│   ├── libraries/           modelo 3D de la placa (.step)
│   └── outputs/             Gerber, taladros, BOM, esquemático en PDF, DRC y vista de la PCB
├── firmware/
│   ├── platformio.ini
│   └── emg_esp32s3/         programa del ESP32-S3 (Arduino IDE o PlatformIO)
└── software/
    ├── interfaz_emg.py      interfaz de visualización y registro
    └── requirements.txt
```

---

## 9. Referencias

1. UNIT Electronics. *Sensor EMG: tutorial completo*. <https://blog.uelectronics.com/electronica/sensor-emg-tutorial-completo/>
2. Instructables. *DIY Muscle Sensor / EMG Circuit for a Microcontroller*. <https://www.instructables.com/Muscle-EMG-Sensor-for-a-Microcontroller/>
3. Upside Down Labs. *BioAmp EXG Pill*. <https://github.com/upsidedownlabs/BioAmp-EXG-Pill>
4. OLIMEX. *SHIELD-EKG-EMG*. <https://www.olimex.com/Products/Duino/Shields/SHIELD-EKG-EMG/open-source-hardware>
5. Hojas de datos de los componentes: [docs/datasheets](docs/datasheets/README.md).

---

## 10. Licencia

El código y la documentación se distribuyen bajo la licencia MIT. Ver [LICENSE](LICENSE).
