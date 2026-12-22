import struct
import math

# Fésű fogainak X pozíciói (a fesu_kalkulalt_v2.stl alapján - 25 fog)
FOG_POZICIOK = [
    -18.6, -17.4, -17.1, -15.9, -15.6, -14.4, -14.1, -12.9, -12.6, -11.4,
    -11.1, -9.9, -9.6, -8.4, -8.1, -6.9, -6.6, -5.4, -5.1, -3.9,
    -3.6, -2.4, -2.1, -0.9, -0.6
]

# Henger paraméterei
HENGER_SUGAR = 7.0
HENGER_HOSSZ = 60.0
TUSKE_HOSSZ = 14.0  # mm
TUSKE_SUGAR = 0.8

# STL háromszögGenerálás
def triangle(v1, v2, v3, normal):
    return struct.pack('<ffffffffffffH',
        normal[0], normal[1], normal[2],
        v1[0], v1[1], v1[2],
        v2[0], v2[1], v2[2],
        v3[0], v3[1], v3[2],
        0)

def cylinder_triangles(radius, length, segments=32):
    tris = []
    for i in range(segments):
        a1 = 2 * math.pi * i / segments
        a2 = 2 * math.pi * (i + 1) / segments
        c1 = (radius * math.cos(a1), radius * math.sin(a1))
        c2 = (radius * math.cos(a2), radius * math.sin(a2))
        # Oldalfalak
        tris.append(triangle(
            (c1[0], c1[1], 0), (c2[0], c2[1], 0), (c2[0], c2[1], length),
            (math.cos(a1), math.sin(a1), 0)
        ))
        tris.append(triangle(
            (c1[0], c1[1], 0), (c2[0], c2[1], length), (c1[0], c1[1], length),
            (math.cos(a1), math.sin(a1), 0)
        ))
    # Végkupak
    for i in range(segments):
        a1 = 2 * math.pi * i / segments
        a2 = 2 * math.pi * (i + 1) / segments
        c1 = (radius * math.cos(a1), radius * math.sin(a1))
        c2 = (radius * math.cos(a2), radius * math.sin(a2))
        # Alsó vég
        tris.append(triangle(
            (0, 0, 0), (c2[0], c2[1], 0), (c1[0], c1[1], 0),
            (0, 0, -1)
        ))
        # Felső vég
        tris.append(triangle(
            (0, 0, length), (c1[0], c1[1], length), (c2[0], c2[1], length),
            (0, 0, 1)
        ))
    return tris

def spike_triangles(x_pos, radius, height, spike_radius, segments=12):
    """Egy tüske háromszögei az adott X pozícióban."""
    tris = []
    # A tüske egy henger, ami a henger felületén ül, X tengely mentén
    # Középpont: (x_pos, radius, height/2)
    for i in range(segments):
        a1 = 2 * math.pi * i / segments
        a2 = 2 * math.pi * (i + 1) / segments
        # Y-Z síkban a henger felületén
        y1 = radius + spike_radius * math.cos(a1)
        z1 = height/2 + spike_radius * math.sin(a1)
        y2 = radius + spike_radius * math.cos(a2)
        z2 = height/2 + spike_radius * math.sin(a2)
        # Oldalfalak
        tris.append(triangle(
            (x_pos - spike_radius, y1, z1),
            (x_pos - spike_radius, y2, z2),
            (x_pos + spike_radius, y2, z2),
            (-1, 0, 0)
        ))
        tris.append(triangle(
            (x_pos - spike_radius, y1, z1),
            (x_pos + spike_radius, y2, z2),
            (x_pos + spike_radius, y1, z1),
            (-1, 0, 0)
        ))
        tris.append(triangle(
            (x_pos + spike_radius, y2, z2),
            (x_pos + spike_radius, y1, z1),
            (x_pos - spike_radius, y1, z1),
            (1, 0, 0)
        ))
        tris.append(triangle(
            (x_pos + spike_radius, y2, z2),
            (x_pos - spike_radius, y1, z1),
            (x_pos - spike_radius, y2, z2),
            (1, 0, 0)
        ))
    # Végkupak
    for i in range(segments):
        a1 = 2 * math.pi * i / segments
        a2 = 2 * math.pi * (i + 1) / segments
        y1 = radius + spike_radius * math.cos(a1)
        z1 = height/2 + spike_radius * math.sin(a1)
        y2 = radius + spike_radius * math.cos(a2)
        z2 = height/2 + spike_radius * math.sin(a2)
        # Hátoldal
        tris.append(triangle(
            (x_pos - spike_radius, y1, z1),
            (x_pos - spike_radius, 0, 0),
            (x_pos - spike_radius, y2, z2),
            (-1, 0, 0)
        ))
        # Előoldal
        tris.append(triangle(
            (x_pos + spike_radius, y1, z1),
            (x_pos + spike_radius, y2, z2),
            (x_pos + spike_radius, 0, 0),
            (1, 0, 0)
        ))
    return tris

# Fő generálás
all_tris = []
# Alaphenger
all_tris.extend(cylinder_triangles(HENGER_SUGAR, HENGER_HOSSZ))
# Tüskék a FOG_POZICIOK szerint
for x in FOG_POZICIOK:
    all_tris.extend(spike_triangles(x, HENGER_SUGAR, TUSKE_HOSSZ, TUSKE_SUGAR))

# STL fájl írása
with open('henger_tuskekkel_uju_v2.stl', 'wb') as f:
    f.write(b'\x00' * 80)  # header
    f.write(struct.pack('<I', len(all_tris)))  # háromszögszám
    for tri in all_tris:
        f.write(tri)

print(f'Generálva: henger_tuskekkel_uju_v2.stl')
print(f'Háromszögek: {len(all_tris)}')
print(f'Tüskék száma: {len(FOG_POZICIOK)}')
print(f'Tüskék X pozíciói: {FOG_POZICIOK}')
