import struct
import math

# C5 = 523.25 Hz, fésűfog hossza ~18.94 mm (kocka alakú, rögzített végén)
# Egy zenedoboz fésűje kromatikus: C5..C7 (25 fog)
NOTES = [
    ("C5", 523.25), ("C#5", 554.37), ("D5", 587.33), ("D#5", 622.25), ("E5", 659.25),
    ("F5", 698.46), ("F#5", 739.99), ("G5", 783.99), ("G#5", 830.61), ("A5", 880.00),
    ("A#5", 932.33), ("B5", 987.77), ("C6", 1046.50), ("C#6", 1108.73), ("D6", 1174.66),
    ("D#6", 1244.51), ("E6", 1318.51), ("F6", 1396.91), ("F#6", 1479.98), ("G6", 1567.98),
    ("G#6", 1661.22), ("A6", 1760.00), ("A#6", 1864.66), ("B6", 1975.53), ("C7", 2093.00),
]

# Euler-Bernoulli: f = (1/2π) * sqrt(E*I/ρ/A) * (β/L)^2, β=1.875 (első módus)
# Egyszerűsítve: L ~ 1/sqrt(f) * const. Kalibráljuk C5-re.
L_C5 = 18.94  # mm
lengths = []
for name, freq in NOTES:
    L = L_C5 * math.sqrt(523.25 / freq)
    lengths.append((name, freq, round(L, 2)))
    print(f"{name}: {freq:.2f} Hz -> {L:.2f} mm")

# Fésű paraméterek
TOOTH_WIDTH = 1.2   # mm
TOOTH_GAP = 0.3     # mm
TOOTH_THICK = 1.7   # mm (Z)
BASE_HEIGHT = 3.0   # mm (fog alja a gerincig)
GERINC_THICK = 2.0  # mm

total_width = len(lengths) * (TOOTH_WIDTH + TOOTH_GAP) - TOOTH_GAP
print(f"Fésű teljes szélesség: {total_width:.1f} mm")

# STL generálás: minden fog egy doboz (box), a gerinc egy doboz alul
# Koordináták: X = szélesség, Y = fog hossza (lefelé -Y), Z = vastagság
# Középre igazítva X=0
min_x = -total_width / 2
max_x = total_width / 2
min_z = 0
max_z = TOOTH_THICK + GERINC_THICK

all_tris = []

def box_tris(cx, cy, cz, w, h, d):
    hw, hh, hd = w/2, h/2, d/2
    x0, x1 = cx-hw, cx+hw
    y0, y1 = cy-hh, cy+hh
    z0, z1 = cz-hd, cz+hd
    v = [
        (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
        (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)
    ]
    faces = [
        (0, 3, 2, 1),  # bottom
        (4, 5, 6, 7),  # top
        (0, 1, 5, 4),  # front
        (2, 3, 7, 6),  # back
        (1, 2, 6, 5),  # right
        (3, 0, 4, 7)   # left
    ]
    tris = []
    for a, b, c, d_ in faces:
        v1 = (v[b][0]-v[a][0], v[b][1]-v[a][1], v[b][2]-v[a][2])
        v2 = (v[c][0]-v[a][0], v[c][1]-v[a][1], v[c][2]-v[a][2])
        nx = v1[1]*v2[2] - v1[2]*v2[1]
        ny = v1[2]*v2[0] - v1[0]*v2[2]
        nz = v1[0]*v2[1] - v1[1]*v2[0]
        norm = math.sqrt(nx*nx + ny*ny + nz*nz)
        if norm == 0:
            continue
        n = (nx/norm, ny/norm, nz/norm)
        tris.append((n, v[a], v[b], v[c]))
        tris.append((n, v[a], v[c], v[d_]))
    return tris

# Fogak
x_pos = min_x + TOOTH_WIDTH/2
for i, (name, freq, L) in enumerate(lengths):
    cy = -L/2
    cz = TOOTH_THICK/2
    all_tris.extend(box_tris(x_pos, cy, cz, TOOTH_WIDTH, L, TOOTH_THICK))
    x_pos += TOOTH_WIDTH + TOOTH_GAP

# Gerinc doboz alul
max_L = max(l for _,_,l in lengths)
cx = 0
cy = -max_L/2 - BASE_HEIGHT/2
cz = TOOTH_THICK + GERINC_THICK/2
all_tris.extend(box_tris(cx, cy, cz, total_width, BASE_HEIGHT, GERINC_THICK))

print(f"Összes háromszög: {len(all_tris)}")

try:
    with open("fesu_kalkulalt_v2.stl", "wb") as f:
        f.write(b"\x00" * 80)
        f.write(struct.pack("<I", len(all_tris)))
        for n, v1, v2, v3 in all_tris:
            f.write(struct.pack("<12f", *n, *v1, *v2, *v3))
            f.write(b"\x00\x00")
    print("Kész: fesu_kalkulalt_v2.stl")
except Exception as e:
    print(f"Hiba íráskor: {e}")
    import traceback
    traceback.print_exc()