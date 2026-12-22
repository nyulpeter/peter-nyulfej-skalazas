import struct
import math

# Fésű fogainak X pozíciói (25 fog) - ezekhez kell igazítani a tüskéket
FOG_POZICIOK = [
    -18.6, -17.4, -17.1, -15.9, -15.6, -14.4, -14.1, -12.9, -12.6, -11.4,
    -11.1, -9.9, -9.6, -8.4, -8.1, -6.9, -6.6, -5.4, -5.1, -3.9,
    -3.6, -2.4, -2.1, -0.9, -0.6
]

# Henger paraméterei
HENGER_HOSSZ = 52.8  # mm
HENGER_ATMERO = 14.0  # mm
HENGER_SUGAR = HENGER_ATMERO / 2.0
TUSKE_MAGASSAG = 7.0  # mm
TUSKE_SUGAR_ALAP = 1.5  # mm
TUSKE_SUGAR_CSUCSA = 0.3  # mm

# Háromszög generálás segédfüggvények
def write_stl_header(f, triangle_count):
    f.write(b'\x00' * 80)
    f.write(struct.pack('<I', triangle_count))

def write_triangle(f, normal, v1, v2, v3):
    f.write(struct.pack('<3f', *normal))
    f.write(struct.pack('<3f', *v1))
    f.write(struct.pack('<3f', *v2))
    f.write(struct.pack('<3f', *v3))
    f.write(struct.pack('<H', 0))

def cylinder_side_triangles(radius, height, segments):
    """Henger oldalfelület háromszögei (normálissal kifelé)."""
    tris = []
    for i in range(segments):
        angle1 = 2 * math.pi * i / segments
        angle2 = 2 * math.pi * (i + 1) / segments
        x1 = radius * math.cos(angle1)
        y1 = radius * math.sin(angle1)
        x2 = radius * math.cos(angle2)
        y2 = radius * math.sin(angle2)
        # Alsó háromszög
        tris.append(((x1, y1, 0), (x2, y2, 0), (x2, y2, height)))
        # Felső háromszög
        tris.append(((x1, y1, 0), (x2, y2, height), (x1, y1, height)))
    return tris

def cylinder_cap_triangles(radius, height, segments, bottom=True):
    """Henger alapja/fedője háromszögei."""
    tris = []
    z = 0 if bottom else height
    normal = (0, 0, -1) if bottom else (0, 0, 1)
    for i in range(1, segments):
        angle1 = 2 * math.pi * 0 / segments
        angle2 = 2 * math.pi * i / segments
        angle3 = 2 * math.pi * (i + 1) / segments
        tris.append((
            (radius * math.cos(angle1), radius * math.sin(angle1), z),
            (radius * math.cos(angle2), radius * math.sin(angle2), z),
            (radius * math.cos(angle3), radius * math.sin(angle3), z)
        ))
    return tris, normal

def cone_triangles(base_radius, height, base_z, segments):
    """Kúp (tüske) háromszögei, alapja base_z-ben, csúcsa base_z+height."""
    tris = []
    for i in range(segments):
        angle1 = 2 * math.pi * i / segments
        angle2 = 2 * math.pi * (i + 1) / segments
        x1 = base_radius * math.cos(angle1)
        y1 = base_radius * math.sin(angle1)
        x2 = base_radius * math.cos(angle2)
        y2 = base_radius * math.sin(angle2)
        # Oldal háromszög
        tris.append(((x1, y1, base_z), (x2, y2, base_z), (0, 0, base_z + height)))
        # Alap háromszög
        tris.append(((x1, y1, base_z), (0, 0, base_z), (x2, y2, base_z)))
    return tris

print("Generálom az új hengert tüskékkel...")

# Henger oldal és alap/fedő háromszögei
segments = 64
side_tris = cylinder_side_triangles(HENGER_SUGAR, HENGER_HOSSZ, segments)
cap_bottom_tris, cap_bottom_normal = cylinder_cap_triangles(HENGER_SUGAR, HENGER_HOSSZ, segments, bottom=True)
cap_top_tris, cap_top_normal = cylinder_cap_triangles(HENGER_SUGAR, HENGER_HOSSZ, segments, bottom=False)

# Tüskék háromszögei
tuske_tris = []
for x_pos in FOG_POZICIOK:
    # A tüske az X tengely mentén van, az Y-Z síkban kúp
    # Forgatjuk: a kúp tengelye az X tengely
    # Ehhez az Y és Z koordinátákat cseréljük/forgatjuk
    tuske_segments = 16
    for i in range(tuske_segments):
        angle1 = 2 * math.pi * i / tuske_segments
        angle2 = 2 * math.pi * (i + 1) / tuske_segments
        y1 = TUSKE_SUGAR_ALAP * math.cos(angle1)
        z1 = TUSKE_SUGAR_ALAP * math.sin(angle1)
        y2 = TUSKE_SUGAR_ALAP * math.cos(angle2)
        z2 = TUSKE_SUGAR_ALAP * math.sin(angle2)
        # Tüske csúcsa az X pozícióban, kifelé mutató (Y-Z síkban)
        # Az alap köre az X = x_pos - egy kis eltolásban
        base_x = x_pos
        tip_x = x_pos + TUSKE_MAGASSAG
        # Oldal
        tuske_tris.append(((base_x, y1, z1), (base_x, y2, z2), (tip_x, 0, 0)))
        # Alap
        tuske_tris.append(((base_x, y1, z1), (base_x, 0, 0), (base_x, y2, z2)))

# Összes háromszög összegyűjtése
all_tris = []
# Henger oldal
for v1, v2, v3 in side_tris:
    all_tris.append((v1, v2, v3))
# Henger alsó alap
for v1, v2, v3 in cap_bottom_tris:
    all_tris.append((v1, v2, v3))
# Henger felső fedő
for v1, v2, v3 in cap_top_tris:
    all_tris.append((v1, v2, v3))
# Tüskék
for v1, v2, v3 in tuske_tris:
    all_tris.append((v1, v2, v3))

print(f"Háromszögek: {len(all_tris)}")
print(f"Tüskék száma: {len(FOG_POZICIOK)}")
print(f"Tüskék X pozíciói: {FOG_POZICIOK}")

# STL fájl írása
output_file = "henger_tuskekkel_uju_v3.stl"
with open(output_file, 'wb') as f:
    write_stl_header(f, len(all_tris))
    for v1, v2, v3 in all_tris:
        # Normális kiszámolása (kereszt szorzat)
        import numpy as np
        v1_arr = np.array(v1, dtype=float)
        v2_arr = np.array(v2, dtype=float)
        v3_arr = np.array(v3, dtype=float)
        edge1 = v2_arr - v1_arr
        edge2 = v3_arr - v1_arr
        normal = np.cross(edge1, edge2)
        norm = np.linalg.norm(normal)
        if norm > 0:
            normal = normal / norm
        else:
            normal = np.array([0.0, 0.0, 1.0])
        write_triangle(f, normal, v1, v2, v3)

print(f"Kész: {output_file}")