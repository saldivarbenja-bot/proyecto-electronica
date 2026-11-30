"""
Genera la caja (base + tapa) para la PCB del sistema EMG a partir de
electronica/kicad/Proyecto electronica 1.kicad_pcb.

Requisitos:  pip install manifold3d trimesh
Uso:         python3 generar_caja.py
Salida:      caja_base.stl, caja_tapa.stl, caja_completa.stl (ambas piezas en una placa de impresion)

Todas las medidas en mm. Coordenadas X/Y tomadas del PCB (KiCad tiene el eje Y
hacia abajo, aqui se invierte para que la caja no quede espejada).
"""
import math, os, re
import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, JoinType, set_circular_segments

set_circular_segments(64)
HERE = os.path.dirname(os.path.abspath(__file__))
PCB_FILE = os.path.join(HERE, "..", "kicad", "Proyecto electronica 1.kicad_pcb")

# ---------------- parametros ----------------
HOLGURA_PCB   = 0.5    # juego entre el borde de la PCB y la pared interior
PARED         = 2.2    # espesor de pared
PISO          = 2.0    # espesor del piso
ALTURA_PINES  = 3.5    # espacio bajo la PCB para las patas THT soldadas (cara B.Cu)
ESPESOR_PCB   = 1.6
ALTURA_INT    = 20.0   # espacio libre sobre la PCB (zocalos 8.5 + ESP32-S3-DevKitC-1 encima)
REBORDE       = 1.5    # ancho del reborde (apoyo perimetral de la PCB)
TAPA          = 2.0    # espesor de la tapa
LABIO_ALTO    = 3.0    # labio de encastre de la tapa
LABIO_ANCHO   = 1.5
LABIO_JUEGO   = 0.25   # juego del encastre por lado
POSTE_D       = 4.0    # postes de la tapa que presionan la PCB
POSTE_JUEGO   = 0.2

Z_PCB_INF = PISO + ALTURA_PINES
Z_PCB_SUP = Z_PCB_INF + ESPESOR_PCB
Z_TOPE    = Z_PCB_SUP + ALTURA_INT        # borde superior de la base


# ---------------- lectura del PCB ----------------
def leer_pcb(path):
    s = open(path, encoding="utf-8").read()
    m = re.search(r'\(gr_poly\s*\(pts((?:\s*\(xy [^)]*\))+)\s*\)\s*\(stroke.*?\(layer "Edge\.Cuts"\)', s, re.S)
    contorno = [(float(x), -float(y)) for x, y in re.findall(r'\(xy ([-\d.]+) ([-\d.]+)\)', m.group(1))]
    return contorno

def P(x, y):           # coordenada KiCad -> coordenada de la caja (Y invertido)
    return (x, -y)

def rect_kicad(x0, y0, x1, y1, r=1.0):
    """Rectangulo (coords KiCad) con esquinas redondeadas."""
    a, b = P(x0, y0), P(x1, y1)
    xs, ys = sorted([a[0], b[0]]), sorted([a[1], b[1]])
    w, h = xs[1] - xs[0], ys[1] - ys[0]
    cs = CrossSection.square((w - 2 * r, h - 2 * r)).translate((xs[0] + r, ys[0] + r))
    return cs.offset(r, JoinType.Round)

contorno = leer_pcb(PCB_FILE)
pcb_cs = CrossSection([contorno])
if pcb_cs.area() < 0:
    pcb_cs = CrossSection([contorno[::-1]])

cavidad   = pcb_cs.offset(HOLGURA_PCB, JoinType.Miter)
exterior  = pcb_cs.offset(HOLGURA_PCB + PARED, JoinType.Round)
apoyo_int = pcb_cs.offset(-REBORDE, JoinType.Miter)

# ---------------- aberturas ----------------
# Tapa: conectores que se usan desde arriba (coordenadas KiCad, margen incluido)
ABERTURAS_TAPA = {
    # J2: JST-XA 2p vertical, bateria +9V  (courtyard 77.75,145.5 - 85.15,154.0)
    "J2 bateria +9V": rect_kicad(77.75 - 1.0, 145.5 - 1.0, 85.15 + 1.0, 154.0 + 1.0),
    # J3: JST-XA 2p vertical, bateria -9V  (courtyard 77.58,178.65 - 84.98,187.15)
    "J3 bateria -9V": rect_kicad(77.58 - 1.0, 178.65 - 0.8, 84.98 + 1.0, 187.15 + 1.0),
    # J1: header 1x5 hacia el modulo Muscle Sensor V3 (cables dupont)
    "J1 sensor EMG":  rect_kicad(79.23 - 1.5, 160.61 - 0.8, 82.77 + 1.5, 174.31 + 0.8),
}

# Base: ranura en U en la pared inferior (lado y~196 del PCB) para el extremo USB
# de la ESP32-S3-DevKitC-1 montada en J4/J5 (J4 pin 22 = GND -> extremo USB).
USB_X0, USB_X1 = 132.5, 162.5                    # ancho de la placa ESP32 + margen
USB_Z0 = Z_PCB_SUP + 9.0                         # bajo la placa ESP32 (zocalo 8.5 + pines)
def ranura_usb(z0, z1):
    return (Manifold.cube((USB_X1 - USB_X0, 20.0, z1 - z0))
            .translate((USB_X0, -205.0, z0)))

# Postes de la tapa que presionan la PCB contra el reborde (zonas sin componentes)
POSTES = [(69.5, 138.0), (69.5, 186.0), (100.0, 138.0),
          (110.0, 192.5), (163.5, 134.5), (163.5, 192.5)]

# ---------------- base ----------------
base = exterior.extrude(Z_TOPE)
base -= apoyo_int.extrude(Z_TOPE).translate((0, 0, PISO))       # hueco bajo la PCB (patas THT)
base -= cavidad.extrude(Z_TOPE).translate((0, 0, Z_PCB_INF))     # alojamiento de la PCB -> deja el reborde
base -= ranura_usb(USB_Z0, Z_TOPE + 1)

# ---------------- tapa (en posicion de montaje) ----------------
tapa = exterior.extrude(TAPA).translate((0, 0, Z_TOPE))
labio_ext = cavidad.offset(-LABIO_JUEGO, JoinType.Miter)
labio = (labio_ext - labio_ext.offset(-LABIO_ANCHO, JoinType.Miter)).extrude(LABIO_ALTO)
labio = labio.translate((0, 0, Z_TOPE - LABIO_ALTO))
labio -= ranura_usb(USB_Z0 - 5, Z_TOPE + 0.01)   # sin labio sobre la ranura USB
tapa += labio
largo_poste = Z_TOPE - (Z_PCB_SUP + POSTE_JUEGO)
for (x, y) in POSTES:
    px, py = P(x, y)
    tapa += Manifold.cylinder(largo_poste, POSTE_D / 2).translate((px, py, Z_PCB_SUP + POSTE_JUEGO))
for nombre, cs in ABERTURAS_TAPA.items():
    tapa -= cs.extrude(TAPA + LABIO_ALTO + 2).translate((0, 0, Z_TOPE - LABIO_ALTO - 1))


# ---------------- exportar ----------------
def a_trimesh(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(vertices=np.asarray(mesh.vert_properties)[:, :3],
                           faces=np.asarray(mesh.tri_verts), process=False)

def al_origen(tm):
    tm = tm.copy()
    b = tm.bounds
    tm.apply_translation((-b[0][0], -b[0][1], -b[0][2]))
    return tm

base_tm = al_origen(a_trimesh(base))
# tapa volteada (cara superior sobre la cama de impresion): rotacion 180 grados en X
tapa_tm = a_trimesh(tapa)
tapa_tm.apply_transform(trimesh.transformations.rotation_matrix(math.pi, (1, 0, 0)))
tapa_tm = al_origen(tapa_tm)

base_tm.export(os.path.join(HERE, "caja_base.stl"))
tapa_tm.export(os.path.join(HERE, "caja_tapa.stl"))
placa = tapa_tm.copy()
placa.apply_translation((0, base_tm.bounds[1][1] + 10, 0))
trimesh.util.concatenate([base_tm, placa]).export(os.path.join(HERE, "caja_completa.stl"))

if __name__ == "__main__":
    for n, t in (("base", base_tm), ("tapa", tapa_tm)):
        e = t.extents
        print(f"{n}: {e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f} mm  estanca={t.is_watertight}  vol={t.volume/1000:.1f} cm3")
