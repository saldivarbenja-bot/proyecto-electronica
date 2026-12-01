# Registros de validación

Ventanas CSV de 2 s guardadas con el botón *Guardar ventana CSV* de `software/interfaz_emg.py` (columnas `tiempo_ms,v_adc_mv,v_entrada_mv,envolvente_mv,estado`) y el video del ensayo.

| Archivo | Contenido |
| --- | --- |
| `req1_reposo_*.csv`, `req1_contraccion_*.csv` | Ventanas del ensayo previo de REQ-1 (reposo y contracción). Respaldo para la demostración en vivo |
| `req2_reposo_*.csv`, `req2_contraccion_*.csv` | Al menos 3 ventanas en reposo y 3 en contracción sostenida para calcular la razón de envolventes de REQ-2 |
| `Parte_III_Video_medicion_EMG.mp4` | Video sincronizado del ensayo (30 s, 1080p, sin audio): brazo del voluntario e interfaz al mismo tiempo. Es el mismo de la diapositiva 8 |

La interfaz guarda los archivos como `registro_emg_AAAAMMDD_HHMMSS.csv` en la carpeta desde donde se ejecuta; renombrarlos al copiarlos aquí. Anotar en `docs/bitacora.md` la fecha, el voluntario (sin datos personales), la posición de los electrodos y la posición del trimpot del sensor de cada registro.
