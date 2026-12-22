import struct
from collections import defaultdict

def read_binary_stl(filename):
    with open(filename, 'rb') as f:
        header = f.read(80)
        triangle_count = struct.unpack('<I', f.read(4))[0]
        vertices = []
        for _ in range(triangle_count):
            normal = f.read(12)
            v1 = struct.unpack('<fff', f.read(12))
            v2 = struct.unpack('<fff', f.read(12))
            v3 = struct.unpack('<fff', f.read(12))
            attr = f.read(2)
            vertices.extend([v1, v2, v3])
        return vertices

def get_x_groups(vertices, tolerance=0.15):
    groups = defaultdict(list)
    for v in vertices:
        x, y, z = v
        found = False
        for gx in groups:
            if abs(x - gx) < tolerance:
                groups[gx].append((x, y, z))
                found = True
                break
        if not found:
            groups[x].append((x, y, z))
    return groups

def get_y_range(vertices):
    ys = [v[1] for v in vertices]
    return min(ys), max(ys), max(ys) - min(ys)

print("=== FÉSŰ (fesu_kalkulalt_v2.stl) ===")
fesu_vertices = read_binary_stl('fesu_kalkulalt_v2.stl')
fesu_groups = get_x_groups(fesu_vertices)
fesu_fogs = []
for x in sorted(fesu_groups.keys()):
    ymin, ymax, length = get_y_range(fesu_groups[x])
    if length > 1.0:
        fesu_fogs.append({'x': x, 'ymin': ymin, 'ymax': ymax, 'length': length})
        print(f"  Fog X={x:.1f}: Y[{ymin:.1f}, {ymax:.1f}] hossza={length:.2f} mm")

print("\n=== HENGER TÜSKÉK (henger_tuskekkel_v8.stl) ===")
henger_vertices = read_binary_stl('henger_tuskekkel_v8.stl')
henger_groups = get_x_groups(henger_vertices)
henger_tuskek = []
for x in sorted(henger_groups.keys()):
    ymin, ymax, length = get_y_range(henger_groups[x])
    if length > 1.0:
        henger_tuskek.append({'x': x, 'ymin': ymin, 'ymax': ymax, 'length': length})
        print(f"  Tüske X={x:.1f}: Y[{ymin:.1f}, {ymax:.1f}] hossza={length:.2f} mm")

print("\n=== EGYEZTETÉS ===")
for fog in fesu_fogs:
    best = None
    best_dx = 999
    for tuske in henger_tuskek:
        dx = abs(fog['x'] - tuske['x'])
        if dx < best_dx:
            best_dx = dx
            best = tuske
    if best:
        dr = abs(fog['length'] - best['length'])
        ok = best_dx < 0.5 and dr < 1.0
        print(f"  Fog X={fog['x']:.1f} <-> Tüske X={best['x']:.1f} | dx={best_dx:.2f} dr={dr:.2f} {'OK' if ok else 'ELTÉRÉS'}")
