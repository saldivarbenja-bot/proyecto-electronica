import csv
import time
from collections import deque
from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np
import serial
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button

# ===================== CONFIGURACION =====================
PUERTO = "COM8"          # Ajustar al puerto COM de tu ESP32-S3
BAUDIOS = 500000
FS_HZ = 1000
VENTANA_SEG = 2.0
N_MUESTRAS = int(FS_HZ * VENTANA_SEG)

TEXTOS_ESTADO = {
    0: ("OK", "#1b7f3a"),
    1: ("ALERTA: SATURACION ALTA (>= 3.05 V en ADC)", "#c62828"),
    2: ("ALERTA: SIN SENAL / SATURACION BAJA", "#ef6c00"),
}

# Buffers circulares para la ventana visible y exportacion
t_buf = deque(maxlen=N_MUESTRAS)
adc_buf = deque(maxlen=N_MUESTRAS)
in_buf = deque(maxlen=N_MUESTRAS)
env_buf = deque(maxlen=N_MUESTRAS)
est_buf = deque(maxlen=N_MUESTRAS)

adquiriendo = False
ultimo_paquete_ts = time.time()
estado_actual = 0

ser = serial.Serial(PUERTO, BAUDIOS, timeout=0.02)
time.sleep(0.5)
ser.reset_input_buffer()
ser.write(b"INFO\n")

# ===================== INTERFAZ GRAFICA =====================
fig, (ax_t, ax_f) = plt.subplots(2, 1, figsize=(10, 7))
plt.subplots_adjust(bottom=0.16, hspace=0.38)

(linea_in,) = ax_t.plot([], [], lw=1.0, label="Entrada reconstruida (mV)", color="#1f77b4")
(linea_env,) = ax_t.plot([], [], lw=1.6, label="Envolvente EMG (mV)", color="#d62728")
ax_t.set_title(f"Adquisicion EMG en tiempo real | fs = {FS_HZ} Hz | Puerto: {PUERTO}")
ax_t.set_xlabel("Tiempo (s)")
ax_t.set_ylabel("Voltaje (mV)")
ax_t.set_ylim(-500, 9500)
ax_t.grid(True, alpha=0.3)
ax_t.legend(loc="upper right")

(linea_fft,) = ax_f.plot([], [], lw=1.1, color="#2e7d32")
ax_f.set_title("Espectro de frecuencia (FFT - ventana actual)")
ax_f.set_xlabel("Frecuencia (Hz)")
ax_f.set_ylabel("Magnitud (mV)")
ax_f.set_xlim(0, FS_HZ / 2)
ax_f.set_ylim(0, 1000)
ax_f.grid(True, alpha=0.3)

texto_estado = fig.text(
    0.5, 0.95, "DETENIDO - Presiona 'Iniciar'",
    ha="center", va="center", fontsize=11, fontweight="bold", color="#444444"
)
texto_info = fig.text(0.02, 0.02, "Archivo: sin guardar", fontsize=9, color="#333333")


def iniciar(_event):
    global adquiriendo, ultimo_paquete_ts
    t_buf.clear()
    adc_buf.clear()
    in_buf.clear()
    env_buf.clear()
    est_buf.clear()
    ser.reset_input_buffer()
    ser.write(b"START\n")
    adquiriendo = True
    ultimo_paquete_ts = time.time()
    texto_estado.set_text("ADQUIRIENDO...")
    texto_estado.set_color("#1b7f3a")


def detener(_event):
    global adquiriendo
    ser.write(b"STOP\n")
    adquiriendo = False
    texto_estado.set_text("DETENIDO")
    texto_estado.set_color("#444444")


def guardar_csv(_event):
    if not t_buf:
        texto_info.set_text("No hay muestras para guardar.")
        return
    nombre = f"registro_emg_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(nombre, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["tiempo_ms", "v_adc_mv", "v_entrada_mv", "envolvente_mv", "estado"])
        for row in zip(t_buf, adc_buf, in_buf, env_buf, est_buf):
            writer.writerow(row)
    texto_info.set_text(f"Guardado: {nombre} ({len(t_buf)} muestras)")


# Botones
ax_btn_start = plt.axes([0.15, 0.05, 0.18, 0.055])
ax_btn_stop = plt.axes([0.38, 0.05, 0.18, 0.055])
ax_btn_save = plt.axes([0.61, 0.05, 0.24, 0.055])

btn_start = Button(ax_btn_start, "Iniciar")
btn_stop = Button(ax_btn_stop, "Detener")
btn_save = Button(ax_btn_save, "Guardar ventana CSV")

btn_start.on_clicked(iniciar)
btn_stop.on_clicked(detener)
btn_save.on_clicked(guardar_csv)


def actualizar(_frame):
    global ultimo_paquete_ts, estado_actual

    while ser.in_waiting:
        raw = ser.readline().decode("utf-8", errors="ignore").strip()
        if not raw:
            continue
        if raw.startswith("#INFO"):
            print(raw)
            continue
        if raw.startswith("#"):
            continue

        partes = raw.split(",")
        if len(partes) != 5:
            continue  # Descarta tramas incompletas/invalidas
        try:
            t_ms = int(partes[0])
            v_adc = int(partes[1])
            v_in = float(partes[2])
            env = float(partes[3])
            est = int(partes[4])
        except ValueError:
            continue

        t_buf.append(t_ms)
        adc_buf.append(v_adc)
        in_buf.append(v_in)
        env_buf.append(env)
        est_buf.append(est)
        estado_actual = est
        ultimo_paquete_ts = time.time()

    # Deteccion de perdida de comunicacion
    if adquiriendo and (time.time() - ultimo_paquete_ts > 1.0):
        texto_estado.set_text("ALERTA: PERDIDA DE COMUNICACION SERIAL")
        texto_estado.set_color("#b71c1c")
        return linea_in, linea_env, linea_fft

    if len(t_buf) >= 16:
        t_s = (np.array(t_buf) - t_buf[0]) / 1000.0
        y_in = np.array(in_buf)
        y_env = np.array(env_buf)

        linea_in.set_data(t_s, y_in)
        linea_env.set_data(t_s, y_env)
        ax_t.set_xlim(max(0.0, t_s[-1] - VENTANA_SEG), max(VENTANA_SEG, t_s[-1]))

        # FFT sin componente DC usando ventana de Hann
        y_ac = y_in - np.mean(y_in)
        ventana = np.hanning(len(y_ac))
        espectro = np.abs(np.fft.rfft(y_ac * ventana)) * (2.0 / np.sum(ventana))
        freqs = np.fft.rfftfreq(len(y_ac), d=1.0 / FS_HZ)

        linea_fft.set_data(freqs, espectro)
        ymax_f = max(200.0, float(np.max(espectro)) * 1.2)
        ax_f.set_ylim(0, ymax_f)

        if adquiriendo:
            msg, color = TEXTOS_ESTADO.get(estado_actual, ("ESTADO DESCONOCIDO", "#666666"))
            texto_estado.set_text(f"ADQUIRIENDO | {msg} | ADC actual: {adc_buf[-1]} mV")
            texto_estado.set_color(color)

    return linea_in, linea_env, linea_fft


ani = FuncAnimation(fig, actualizar, interval=40, blit=False, cache_frame_data=False)

try:
    plt.show()
finally:
    if ser.is_open:
        ser.write(b"STOP\n")
        ser.close()