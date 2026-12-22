import struct
import math

# Fésű fogainak X pozíciói (a fesu_kalkulalt_v2.stl alapján)
FOG_POZICIOK = [
    -18.6, -17.4, -17.1, -15.9, -15.6, -14.4, -14.1, -12.9, -12.6, -11.4,
    -11.1, -9.9, -9.6, -8.4, -8.1, -6.9, -6.6, -5.4, -5.1, -3.9,
    -3.6, -2.4, -2.1, -0.9, -0.6
]

# Henger paraméterei
HENGER_SUGAR = 7.0  # mm
HENGER_HOSSZ = 52.8  # mm (X tengely mentén)
TUSKE_MAGASSAG = 2.0  # mm
TUSKE_SUGAR = 0.8  # mm

# Tüskék pozíciói X tengelyen (középre igazítva a hengerhez)
# A henger középe X=0, hossza 52.8 -> tartomány: -26.4 .. +26.4
# A fogak -18.6 .. -0.6 között vannak -> jobbra kell tolni
# Henger középpontja X=0, fogak középpontja ~(-18.6 + -0.6)/2 = -9.6
# Tehát a tüskék X pozíciói = fog_X + 9.6 (hogy középre essenek)
TUSKE_X = [x + 9.6 for x in FOG_POZICIOK]

def write_binary_stl(filename, triangles):
    with open(filename, 'wb') as f:
        f.write(b'\x00' * 80)  # header
        f.write(struct.pack('<I', len(triangles)))  # triangle count
        for tri in triangles:
            f.write(struct.pack('<12f', *tri))
            f.write(struct.pack('<H', 0))  # attribute byte count

def make_box(x_center, y_center, z_center, w, h, d):
    """Box háromszögekkel: középpont, szélesség(X), magasság(Y), mélység(Z)"""
    hw, hh, hd = w/2, h/2, d/2
    vertices = [
        [x_center - hw, y_center - hh, z_center - hd],
        [x_center + hw, y_center - hh, z_center - hd],
        [x_center + hw, y_center + hh, z_center - hd],
        [x_center - hw, y_center + hh, z_center - hd],
        [x_center - hw, y_center - hh, z_center + hd],
        [x_center + hw, y_center - hh, z_center + hd],
        [x_center + hw, y_center + hh, z_center + hd],
        [x_center - hw, y_center + hh, z_center + hd],
    ]
    faces = [
        [0, 1, 2], [0, 2, 3],  # bottom
        [4, 7, 6], [4, 6, 5],  # top
        [0, 4, 5], [0, 5, 1],  # front
        [1, 5, 6], [1, 6, 2],  # right
        [2, 6, 7], [2, 7, 3],  # back
        [3, 7, 4], [3, 4, 0],  # left
    ]
    tris = []
    for face in faces:
        v0, v1, v2 = [vertices[i] for i in face]
        # normal calculation
        u = [v1[i] - v0[i] for i in range(3)]
        v = [v2[i] - v0[i] for i in range(3)]
        nx = u[1]*v[2] - u[2]*v[1]
        ny = u[2]*v[0] - u[0]*v[2]
        nz = u[0]*v[1] - u[1]*v[0]
        norm = math.sqrt(nx*nx + ny*ny + nz*nz)
        if norm > 0:
            nx, ny, nz = nx/norm, ny/norm, nz/norm
        tris.append([nx, ny, nz] + v0 + v1 + v2)
    return tris

def make_cylinder(radius, height, segments=32):
    """Fekvő henger (X tengely mentén) háromszögekkel"""
    tris = []
    half_h = height / 2
    for i in range(segments):
        a1 = 2 * math.pi * i / segments
        a2 = 2 * math.pi * (i + 1) / segments
        y1, z1 = radius * math.cos(a1), radius * math.sin(a1)
        y2, z2 = radius * math.cos(a2), radius * math.sin(a2)
        # Side faces
        v0 = [-half_h, y1, z1]
        v1 = [-half_h, y2, z2]
        v2 = [half_h, y2, z2]
        v3 = [half_h, y1, z1]
        # Normal pointing outward
        nx, ny, nz = 0, math.cos((a1+a2)/2), math.sin((a1+a2)/2)
        tris.append([nx, ny, nz] + v0 + v1 + v2)
        tris.append([nx, ny, nz] + v0 + v2 + v3)
        # End caps
        # Left cap (-half_h)
        tris.append([-1, 0, 0] + [-half_h, 0, 0] + [-half_h, y2, z2] + [-half_h, y1, z1])
        # Right cap (half_h)
        tris.append([1, 0, 0] + [half_h, 0, 0] + [half_h, y1, z1] + [half_h, y2, z2])
    return tris

def make_cone_tip(x_base, radius, height, segments=16):
    """Tüské teteje (kúp) - x_base a tüské bázis X pozíciója"""
    tris = []
    for i in range(segments):
        a1 = 2 * math.pi * i / segments
        a2 = 2 * math.pi * (i + 1) / segments
        y1, z1 = radius * math.cos(a1), radius * math.sin(a1)
        y2, z2 = radius * math.cos(a2), radius * math.sin(a2)
        # Side
        v0 = [x_base, y1, z1]
        v1 = [x_base, y2, z2]
        v2 = [x_base + height, 0, 0]
        nx = height
        ny = (y1 + y2) / 2
        nz = (z1 + z2) / 2
        norm = math.sqrt(nx*nx + ny*ny + nz*nz)
        if norm > 0:
            nx, ny, nz = nx/norm, ny/norm, nz/norm
        tris.append([nx, ny, nz] + v0 + v1 + v2)
        # Base
        tris.append([-1, 0, 0] + [x_base, 0, 0] + [x_base, y2, z2] + [x_base, y1, z1])
    return tris

print("Generálom az új hengert tüskékkel...")
print(f"Tüskék száma: {len(TUSKE_X)}")
print(f"Tüskék X pozíciói: {[round(x, 1) for x in TUSKE_X]}")

all_tris = []

# 1. Henger teste
all_tris.extend(make_cylinder(HENGER_SUGAR, HENGER_HOSSZ, segments=32))

# 2. Tüskék (kocka + kúp teteje)
for tx in TUSKE_X:
    # Tüské törzse (kocka a henger felületén)
    # A henger felülete X tengelyben: Y^2 + Z^2 = R^2
    # A tüské a henger külső felületén ül, Y irányban kifelé néz
    # Középpont: X=tx, Y=HENGER_SUGAR + TUSKE_MAGASSAG/2, Z=0
    # Méretek: X=TUSKE_SUGAR*2, Y=TUSKE_MAGASSAG, Z=TUSKE_SUGAR*2
    all_tris.extend(make_box(
        tx,
        HENGER_SUGAR + TUSKE_MAGASSAG/2,
        0,
        TUSKE_SUGAR * 2,
        TUSKE_MAGASSAG,
        TUSKE_SUGAR * 2
    ))
    # Tüské teteje (kúp)
    all_tris.extend(make_cone_tip(
        tx + TUSKE_MAGASSAG,
        TUSKE_SUGAR,
        TUSKE_MAGASSAG / 2
    ))

write_binary_stl("henger_tuskekkel_uju.stl", all_tris)
print(f"Kész: henger_tuskekkel_uju.stl, háromszögek: {len(all_tris)}")
