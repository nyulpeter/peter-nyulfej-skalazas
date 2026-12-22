import struct
import math

# Fésű fogainak X pozíciói (25 fog) - ezekhez igazítjuk a hengert is
FOG_POZICIOK = [
    -18.6, -17.4, -17.1, -15.9, -15.6, -14.4, -14.1, -12.9, -12.6, -11.4,
    -11.1, -9.9, -9.6, -8.4, -8.1, -6.9, -6.6, -5.4, -5.1, -3.9,
    -3.6, -2.4, -2.1, -0.9, -0.6
]

# Kromatikus hangok C5-tól C7-ig (25 fog)
NOTES = [
    ("C5", 523.25), ("C#5", 554.37), ("D5", 587.33), ("D#5", 622.25), ("E5", 659.25),
    ("F5", 698.46), ("F#5", 739.99), ("G5", 783.99), ("G#5", 830.61), ("A5", 880.00),
    ("A#5", 932.33), ("B5", 987.77), ("C6", 1046.50), ("C#6", 1108.73), ("D6", 1174.66),
    ("D#6", 1244.51), ("E6", 1318.51), ("F6", 1396.91), ("F#6", 1479.98), ("G6", 1567.98),
    ("G#6", 1661.22), ("A6", 1760.00), ("A#6", 1864.66), ("B6", 1975.53), ("C7", 2093.00)
]

# Fog hosszak kiszámítása frekvenciából (kocka alakú, rögzített végén)
# f = (1.875^2 / 2π) * sqrt(E*I / ρ*A) / L^2  ->  L = sqrt(konstans / f)
# Empirikus állandó a C5=18.94 mm-hez: L = 18.94 * sqrt(523.25 / f)
FOG_HOSSZAK = []
for name, freq in NOTES:
    hoss = 18.94 * math.sqrt(523.25 / freq)
    FOG_HOSSZAK.append(hoss)
    print(f"{name}: {freq:.2f} Hz -> {hoss:.2f} mm")

# Fésű geometria: fogak Y=-hossztól 0-ig, Z=0..1.7 mm, X=FOG_POZICIOK
# Fog vastagsága (X irányban): 0.6 mm, köztük 0.6 mm rés
FOG_SZEL = 0.6
RES_SZEL = 0.6
FESU_Z = 1.7
FESU_Y_ALAP = 0.0  # fog teteje

# Háromszög lista: minden fog = 1 doboz = 12 háromszög
tris = []

for i, (x_poz, hoss) in enumerate(zip(FOG_POZICIOK, FOG_HOSSZAK)):
    x_min = x_poz - FOG_SZEL / 2
    x_max = x_poz + FOG_SZEL / 2
    y_min = -hoss
    y_max = 0.0
    z_min = 0.0
    z_max = FESU_Z
    
    # Doboz 8 csúcsa
    v = [
        (x_min, y_min, z_min), (x_max, y_min, z_min), (x_max, y_max, z_min), (x_min, y_max, z_min),
        (x_min, y_min, z_max), (x_max, y_min, z_max), (x_max, y_max, z_max), (x_min, y_max, z_max)
    ]
    # 12 háromszög (6 oldal × 2)
    faces = [
        (0, 2, 1), (0, 3, 2),  # alsó (Y min)
        (4, 5, 6), (4, 6, 7),  # felső (Y max)
        (0, 1, 5), (0, 5, 4),  # Y min oldal
        (2, 3, 7), (2, 7, 6),  # Y max oldal
        (1, 2, 6), (1, 6, 5),  # X max oldal
        (3, 0, 4), (3, 4, 7)   # X min oldal
    ]
    for a, b, c in faces:
        # Normál vektor kiszámítása (jobb kéz szabály)
        u = (v[b][0]-v[a][0], v[b][1]-v[a][1], v[b][2]-v[a][2])
        w = (v[c][0]-v[a][0], v[c][1]-v[a][1], v[c][2]-v[a][2])
        nx = u[1]*w[2] - u[2]*w[1]
        ny = u[2]*w[0] - u[0]*w[2]
        nz = u[0]*w[1] - u[1]*w[0]
        norm = math.sqrt(nx*nx + ny*ny + nz*nz)
        if norm > 0:
            nx, ny, nz = nx/norm, ny/norm, nz/norm
        tris.append((nx, ny, nz, v[a], v[b], v[c]))

# Alap lap a fogak alatt (Y=-max_hossztól 0-ig, X=-20..10, Z=0..0.3)
max_hoss = max(FOG_HOSSZAK)
alap_z = 0.3
alap_v = [
    (-20.0, -max_hoss, 0.0), (10.0, -max_hoss, 0.0), (10.0, 0.0, 0.0), (-20.0, 0.0, 0.0),
    (-20.0, -max_hoss, alap_z), (10.0, -max_hoss, alap_z), (10.0, 0.0, alap_z), (-20.0, 0.0, alap_z)
]
alap_faces = [
    (0, 2, 1), (0, 3, 2),
    (4, 5, 6), (4, 6, 7),
    (0, 1, 5), (0, 5, 4),
    (2, 3, 7), (2, 7, 6),
    (1, 2, 6), (1, 6, 5),
    (3, 0, 4), (3, 4, 7)
]
for a, b, c in alap_faces:
    u = (alap_v[b][0]-alap_v[a][0], alap_v[b][1]-alap_v[a][1], alap_v[b][2]-alap_v[a][2])
    w = (alap_v[c][0]-alap_v[a][0], alap_v[c][1]-alap_v[a][1], alap_v[c][2]-alap_v[a][2])
    nx = u[1]*w[2] - u[2]*w[1]
    ny = u[2]*w[0] - u[0]*w[2]
    nz = u[0]*w[1] - u[1]*w[0]
    norm = math.sqrt(nx*nx + ny*ny + nz*nz)
    if norm > 0:
        nx, ny, nz = nx/norm, ny/norm, nz/norm
    tris.append((nx, ny, nz, alap_v[a], alap_v[b], alap_v[c]))

# Bináris STL írás
with open("fesu_kalkulalt_v3.stl", "wb") as f:
    f.write(b"\x00" * 80)  # header
    f.write(struct.pack("<I", len(tris)))  # háromszögszám
    for nx, ny, nz, v1, v2, v3 in tris:
        f.write(struct.pack("<3f", nx, ny, nz))
        f.write(struct.pack("<3f", v1[0], v1[1], v1[2]))
        f.write(struct.pack("<3f", v2[0], v2[1], v2[2]))
        f.write(struct.pack("<3f", v3[0], v3[1], v3[2]))
        f.write(struct.pack("<H", 0))  # attribute byte count

print(f"\nKész: fesu_kalkulalt_v3.stl, {len(tris)} háromszög ({len(tris)//12} doboz = {len(FOG_POZICIOK)} fog + 1 alap)")