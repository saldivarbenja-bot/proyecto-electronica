# Caja impresa 3D para la PCB EMG

Caja de dos piezas (base + tapa) generada a partir del contorno `Edge.Cuts` y de la
posicion de los componentes de `electronica/kicad/Proyecto electronica 1.kicad_pcb`.

![Vista de la caja](vista_caja.png)

| Archivo | Contenido |
| --- | --- |
| `caja_base.stl` | Base: 108.3 x 72.7 x 27.1 mm |
| `caja_tapa.stl` | Tapa, ya volteada para imprimir (cara superior sobre la cama) |
| `caja_completa.stl` | Las dos piezas en una sola placa de impresion |
| `generar_caja.py` | Script parametrico que genera los STL (`pip install manifold3d trimesh`) |

## Aberturas

| Conector | Abertura |
| --- | --- |
| J2 (JST-XA, bateria +9V) | Ventana en la tapa sobre el conector |
| J3 (JST-XA, bateria -9V) | Ventana en la tapa sobre el conector |
| J1 (header 1x5, Muscle Sensor V3) | Ventana en la tapa para los cables dupont |
| J4/J5 (ESP32-S3-DevKitC-1) | Ranura en U de 30 x 11 mm en la pared del lado del USB (J4 pin 22 = GND) |

## Montaje

- La PCB no tiene agujeros de montaje, asi que se apoya sobre un reborde perimetral de
  1.5 mm a 3.5 mm del piso (espacio para las patas THT soldadas en la cara inferior).
- La tapa encaja a presion con un labio interior (juego 0.25 mm por lado) y tiene 6 postes
  que presionan la PCB contra el reborde en zonas sin componentes.
- Hay 20 mm libres sobre la PCB para la ESP32 montada sobre los zocalos.

## Impresion

PLA o PETG, capa de 0.2 mm, 3 perimetros, 20 % de relleno, sin soportes.
Las holguras se ajustan en la cabecera de `generar_caja.py`.
