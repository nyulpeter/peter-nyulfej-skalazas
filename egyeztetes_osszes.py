import struct
import re
from collections import defaultdict

def read_ascii_stl(filename):
    vertices = []
    with open(filename, 'r') as f:
        content = f.read()
    vertex_pattern = re.compile(r'vertex\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)')
    for match in vertex_pattern.finditer(content):
        x, y, z = map(float, match.groups())
        vertices.append((x, y, z))
    return vertices

def read_binary_stl(filename):
    vertices = []
    with open(filename, 'rb') as f:
        header = f.read(80)
        triangle_count = struct.unpack('<I', f.read(4))[0]
        for _ in range(triangle_count):
            f.read(12)  # normal
            for _ in range(3):
                x, y, z = struct.unpack('<fff', f.read(12))
                vertices.append((x, y, z))
            f.read(2)  # attribute
    return vertices

def read_stl(filename):
    with open(filename, 'rb') as f:
        first_bytes = f.read(6)
    if first_bytes.startswith(b'solid'):
        return read_ascii_stl(filename)
    else:
        return read_binary_stl(filename)

def group_by_x(vertices, tolerance=0.15):
    groups = defaultdict(list)
    for x, y, z in vertices:
        key = round(x / tolerance) * tolerance
        groups[key].append(y)
    return groups

def get_ranges(groups):
    ranges = {}
    for x, ys in sorted(groups.items()):
        if len(ys) >= 3:
            y_min, y_max = min(ys), max(ys)
            ranges[x] = (y_min, y_max, y_max - y_min)
    return ranges

print('=== HENGER TÜSKÉK (ASCII) ===')
henger_vertices = read_stl('henger_tuskekkel_v8.stl')
henger_groups = group_by_x(henger_vertices)
henger_ranges = get_ranges(henger_groups)
for x, (ymin, ymax, length) in sorted(henger_ranges.items()):
    print(f'  X={x:.1f}: Y[{ymin:.1f}, {ymax:.1f}] hossz={length:.2f} mm')

print('\n=== FÉSŰ FOGAK (bináris) ===')
fesu_vertices = read_stl('fesu_kalkulalt_v2.stl')
fesu_groups = group_by_x(fesu_vertices)
fesu_ranges = get_ranges(fesu_groups)
for x, (ymin, ymax, length) in sorted(fesu_ranges.items()):
    print(f'  X={x:.1f}: Y[{ymin:.1f}, {ymax:.1f}] hossz={length:.2f} mm')

print('\n=== EGYEZTETÉS ===')
for fx, (fymin, fymax, flen) in sorted(fesu_ranges.items()):
    best_hx = min(henger_ranges.keys(), key=lambda hx: abs(hx - fx))
    hymin, hymax, hlen = henger_ranges[best_hx]
    dx = fx - best_hx
    dy_center = (fymax + fymin)/2 - (hymax + hymin)/2
    ok = abs(dx) < 0.5 and abs(dy_center) < 0.5
    print(f'  Fog X={fx:.1f} -> Tüske X={best_hx:.1f} | dx={dx:.2f} dy={dy_center:.2f} | {"OK" if ok else "ELTÉR"}')