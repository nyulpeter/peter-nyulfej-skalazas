import struct
import re
from collections import defaultdict

# A fésű fogainak definiált X pozíciói (25 fog)
FOG_POZICIOK = [
    -18.6, -17.4, -17.1, -15.9, -15.6, -14.4, -14.1, -12.9, -12.6, -11.4,
    -11.1, -9.9, -9.6, -8.4, -8.1, -6.9, -6.6, -5.4, -5.1, -3.9,
    -3.6, -2.4, -2.1, -0.9, -0.6
]

def read_stl_vertices(filename):
    """Automatikusan felismeri ASCII vagy bináris STL formátumot."""
    with open(filename, 'rb') as f:
        header = f.read(80)
        # ASCII STL esetén a header szöveges, binárisnál bármilyen bájt
        f.seek(0)
        first_bytes = f.read(5).decode('ascii', errors='ignore')
        
    if first_bytes.startswith('solid'):
        return read_ascii_stl(filename)
    else:
        return read_binary_stl(filename)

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
        f.read(80)  # header
        num_triangles = struct.unpack('<I', f.read(4))[0]
        for _ in range(num_triangles):
            f.read(12)  # normal vector
            for _ in range(3):  # 3 vertices
                x, y, z = struct.unpack('<fff', f.read(12))
                vertices.append((x, y, z))
            f.read(2)  # attribute byte count
    return vertices

def analyze_model(filename, label):
    vertices = read_stl_vertices(filename)
    groups = defaultdict(list)
    for x, y, z in vertices:
        groups[round(x, 1)].append(y)
    
    print(f'=== {label} ({filename}) ===')
    print(f'Összes csúcs: {len(vertices)}')
    print(f'X csoportok: {len(groups)}')
    print(f'#    Def_X    Tal_X     Y_min     Y_max    Hossz    Diff')
    
    sorted_x = sorted(groups.keys())
    for i, def_x in enumerate(FOG_POZICIOK):
        if i < len(sorted_x):
            tal_x = sorted_x[i]
            ys = groups[tal_x]
            y_min, y_max = min(ys), max(ys)
            hossz = y_max - y_min
            diff = tal_x - def_x
            print(f'{i+1:2d}    {def_x:6.1f}    {tal_x:6.1f}    {y_min:7.2f}    {y_max:7.2f}    {hossz:6.2f}   {diff:+.2f}')
        else:
            print(f'{i+1:2d}    {def_x:6.1f}    N/A')
    print()
    return groups

if __name__ == '__main__':
    fesu_groups = analyze_model('fesu_kalkulalt_v2.stl', 'FÉSŰ')
    henger_groups = analyze_model('henger_tuskekkel_uju_v2.stl', 'HENGER')
    
    # Összehasonlítás
    print('=== ÖSSZEHASONLÍTÁS ===')
    fesu_x = sorted(fesu_groups.keys())
    henger_x = sorted(henger_groups.keys())
    for i, def_x in enumerate(FOG_POZICIOK):
        if i < len(fesu_x) and i < len(henger_x):
            fx, hx = fesu_x[i], henger_x[i]
            fy_min, fy_max = min(fesu_groups[fx]), max(fesu_groups[fx])
            hy_min, hy_max = min(henger_groups[hx]), max(henger_groups[hx])
            f_len = fy_max - fy_min
            h_len = hy_max - hy_min
            dx = fx - hx
            print(f'{i+1:2d} Def:{def_x:6.1f}  Fésű:{fx:6.1f} Y[{fy_min:6.2f},{fy_max:6.2f}]={f_len:5.2f}  Henger:{hx:6.1f} Y[{hy_min:6.2f},{hy_max:6.2f}]={h_len:5.2f}  dX={dx:+.2f}')