import struct
import math

# Fésű fogainak X pozíciói (25 fog) - ezekhez kell igazítani a tüskéket
FOG_POZICIOK = [
    -18.6, -17.4, -17.1, -15.9, -15.6, -14.4, -14.1, -12.9, -12.6, -11.4,
    -11.1, -9.9, -9.6, -8.4, -8.1, -6.9, -6.6, -5.4, -5.1, -3.9,
    -3.6, -2.4, -2.1, -0.9, -0.6
]

HENGER_SUGAR = 7.0
HENGER_HOSSZ = 52.8
TUSKE_MAGASSAG = 14.0
TUSKE_SUGAR_ALAP = 0.6
TUSKE_SUGAR_CSUC = 0.1
TUSKE_FOK = 30

facets = []

def add_triangle(v1, v2, v3):
    # normal számítása
    ux, uy, uz = v2[0]-v1[0], v2[1]-v1[1], v2[2]-v1[2]
    vx, vy, vz = v3[0]-v1[0], v3[1]-v1[1], v3[2]-v1[2]
    nx = uy*vz - uz*vy
    ny = uz*vx - ux*vz
    nz = ux*vy - uy*vx
    length = math.sqrt(nx*nx + ny*ny + nz*nz)
    if length > 0:
        nx, ny, nz = nx/length, ny/length, nz/length
    facets.append((nx, ny, nz, v1, v2, v3))

# Henger alap test (sima henger a tüskék nélkül)
# Oldalfalak: sokszög közelítés
OLDALAK = 72  # 5 fokos lépés
for i in range(OLDALAK):
    a1 = 2*math.pi*i/OLDALAK
    a2 = 2*math.pi*(i+1)/OLDALAK
    x1 = HENGER_SUGAR * math.cos(a1)
    y1 = HENGER_SUGAR * math.sin(a1)
    x2 = HENGER_SUGAR * math.cos(a2)
    y2 = HENGER_SUGAR * math.sin(a2)
    # Alsó alap
    add_triangle((0, 0, 0), (x2, y2, 0), (x1, y1, 0))
    # Felső alap
    add_triangle((0, 0, HENGER_HOSSZ), (x1, y1, HENGER_HOSSZ), (x2, y2, HENGER_HOSSZ))
    # Oldalfalak
    add_triangle((x1, y1, 0), (x2, y2, 0), (x2, y2, HENGER_HOSSZ))
    add_triangle((x1, y1, 0), (x2, y2, HENGER_HOSSZ), (x1, y1, HENGER_HOSSZ))

# Tüskék (kúpok) a FOG_POZICIOK szerint
for fog_x in FOG_POZICIOK:
    # Tüske középpontja a henger felső felületén
    cx = 0
    cy = HENGER_SUGAR
    cz = HENGER_HOSSZ + fog_x  # X tengely = henger hossza
    # Kúp generálása
    KUP_OLDALAK = 12
    for j in range(KUP_OLDALAK):
        a1 = 2*math.pi*j/KUP_OLDALAK
        a2 = 2*math.pi*(j+1)/KUP_OLDALAK
        bx1 = TUSKE_SUGAR_ALAP * math.cos(a1)
        by1 = TUSKE_SUGAR_ALAP * math.sin(a1)
        bx2 = TUSKE_SUGAR_ALAP * math.cos(a2)
        by2 = TUSKE_SUGAR_ALAP * math.sin(a2)
        # Alap háromszög
        add_triangle((cx+bx1, cy+by1, cz), (cx+bx2, cy+by2, cz), (cx, cy, cz+TUSKE_MAGASSAG))
        # Oldalak
        add_triangle((cx+bx1, cy+by1, cz), (cx, cy, cz+TUSKE_MAGASSAG), (cx+bx2, cy+by2, cz))

# ASCII STL írás
with open('henger_tuskekkel_uju_v4.stl', 'w') as f:
    f.write('solid henger_tuskekkel_uju_v4\n')
    for nx, ny, nz, v1, v2, v3 in facets:
        f.write(f'  facet normal {nx:.6f} {ny:.6f} {nz:.6f}\n')
        f.write('    outer loop\n')
        for v in (v1, v2, v3):
            f.write(f'      vertex {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n')
        f.write('    endloop\n')
        f.write('  endfacet\n')
    f.write('endsolid henger_tuskekkel_uju_v4\n')

print(f'Generálva: henger_tuskekkel_uju_v4.stl')
print(f'Háromszögek: {len(facets)}')
print(f'Tüskék száma: {len(FOG_POZICIOK)}')
print(f'Tüskék X pozíciói: {FOG_POZICIOK}')