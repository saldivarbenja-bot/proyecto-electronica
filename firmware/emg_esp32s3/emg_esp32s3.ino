#include <Arduino.h>
#include <math.h>

// ===================== CONFIGURACION HARDWARE =====================
const int PIN_EMG = 20;                    // J4 pin 4 -> GPIO 20 (ADC2_CH9)
const unsigned long BAUDIOS = 500000;      // Suficiente para 1000 Hz sin saturar buffer
const unsigned long FS_HZ = 1000;          // Frecuencia de muestreo (Nyquist = 500 Hz)
const unsigned long PERIODO_US = 1000000UL / FS_HZ;

// Ganancia teorica de la PCB: (3.3k/6.8k) * (6.8k/6.8k) * (5.1k/(2k+5.1k))
const float GANANCIA_PCB = 0.3486f;

// Umbrales de deteccion de fallas (en mV medidos en el ADC)
const int UMBRAL_SAT_ALTA_MV = 3050;       // Cerca del tope del ADC (ADC_11db)
const int UMBRAL_SAT_BAJA_MV = 20;         // Cerca de 0 V
const int MUESTRAS_SIN_SENAL = 200;        // 200 ms seguidos en <= 20 mV -> alerta

// Codigos de estado enviados al PC
enum EstadoSenal {
  ESTADO_OK = 0,
  ESTADO_SAT_ALTA = 1,
  ESTADO_SIN_SENAL_O_SAT_BAJA = 2
};

// ===================== VARIABLES DE ESTADO =====================
bool adquiriendo = false;
unsigned long ultimoMuestreoUs = 0;
unsigned long tiempoInicioMs = 0;

float lineaBaseMv = 0.0f;
float envolventeMv = 0.0f;
int contadorBaja = 0;

// ===================== FUNCIONES MODULARES =====================
void inicializarADC() {
  analogReadResolution(12);
  analogSetPinAttenuation(PIN_EMG, ADC_11db); // Rango ~0 a 3100 mV
}

void enviarInfoSistema() {
  Serial.printf("#INFO,FS_HZ=%lu,PIN=GPIO%d,RES_BITS=12,GANANCIA_PCB=%.4f,ESTADO=%s\n",
                FS_HZ, PIN_EMG, GANANCIA_PCB, adquiriendo ? "ACTIVO" : "DETENIDO");
}

int adquirirMuestraADC() {
  return analogReadMilliVolts(PIN_EMG);
}

EstadoSenal detectarFalla(int mvAdc) {
  if (mvAdc >= UMBRAL_SAT_ALTA_MV) {
    contadorBaja = 0;
    return ESTADO_SAT_ALTA;
  }
  if (mvAdc <= UMBRAL_SAT_BAJA_MV) {
    if (contadorBaja < MUESTRAS_SIN_SENAL) contadorBaja++;
    if (contadorBaja >= MUESTRAS_SIN_SENAL) {
      return ESTADO_SIN_SENAL_O_SAT_BAJA;
    }
  } else {
    contadorBaja = 0;
  }
  return ESTADO_OK;
}

void procesarYEnviarMuestra(int mvAdc) {
  unsigned long tMs = millis() - tiempoInicioMs;

  // 1) Reconstruccion aproximada del voltaje en la entrada J1 (pin 4.b)
  float vEntradaMv = mvAdc / GANANCIA_PCB;

  // 2) Estimacion de linea base (filtro pasaaltos digital ~8 Hz a fs=1000 Hz)
  lineaBaseMv = 0.95f * lineaBaseMv + 0.05f * vEntradaMv;
  float emgCentradaMv = vEntradaMv - lineaBaseMv;

  // 3) Envolvente EMG (rectificacion + pasabajos digital ~5 Hz)
  envolventeMv = 0.97f * envolventeMv + 0.03f * fabs(emgCentradaMv);

  // 4) Diagnostico de saturacion o perdida de senal
  EstadoSenal estado = detectarFalla(mvAdc);

  // Protocolo CSV: tiempo_ms,v_adc_mv,v_entrada_mv,envolvente_mv,estado
  Serial.printf("%lu,%d,%.1f,%.1f,%d\n", tMs, mvAdc, vEntradaMv, envolventeMv, (int)estado);
}

void procesarComandosSerial() {
  if (!Serial.available()) return;

  String cmd = Serial.readStringUntil('\n');
  cmd.trim();
  cmd.toUpperCase();

  if (cmd == "START") {
    adquiriendo = true;
    tiempoInicioMs = millis();
    ultimoMuestreoUs = micros();
    contadorBaja = 0;
    lineaBaseMv = adquirirMuestraADC() / GANANCIA_PCB;
    envolventeMv = 0.0f;
    Serial.println("#ACK,START");
  } else if (cmd == "STOP") {
    adquiriendo = false;
    Serial.println("#ACK,STOP");
  } else if (cmd == "INFO") {
    enviarInfoSistema();
  }
}

// ===================== CICLO PRINCIPAL =====================
void setup() {
  Serial.begin(BAUDIOS);
  inicializarADC();
  delay(300);
  enviarInfoSistema();
}

void loop() {
  procesarComandosSerial();

  if (!adquiriendo) return;

  unsigned long ahoraUs = micros();
  if (ahoraUs - ultimoMuestreoUs >= PERIODO_US) {
    // Mantiene cadencia estable; evita acumulacion si hubo retraso
    if (ahoraUs - ultimoMuestreoUs > 5 * PERIODO_US) {
      ultimoMuestreoUs = ahoraUs;
    } else {
      ultimoMuestreoUs += PERIODO_US;
    }

    int mvAdc = adquirirMuestraADC();
    procesarYEnviarMuestra(mvAdc);
  }
}