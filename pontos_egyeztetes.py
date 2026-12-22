import struct
import re
from collections import defaultdict

# A fésű fogainak definiált X pozíciói (25 fog)
FOG_POZICIOK = [
    -18.6, -17.4, -17.1, -15.9, -15.6, -14.4, -14.1, -12.9, -12.6,
    -11.4, -11.1, -9.9, -9.6, -8.4, -8.1, -6.9, -6.6, -5.4,
    -5.1, -3.9, -3.6, -2.4, -2.1, -0.9, -0.6
]

def read_binary_stl(filename):
    vertices = []
    with open(filename, 'rb') as f:
        f.read(80)  # header
        n_tris = struct.unpack('<I', f.read(4))[0]
        for _ in range(n_tris):
            f.read(12)  # normal
            for _ in range(3):
                x, y, z = struct.unpack('<fff', f.read(12))
                vertices.append((x, y, z))
            f.read(2)  # attribute
    return vertices

def read_ascii_stl(filename):
    vertices = []
    with open(filename, 'r') as f:
        content = f.read()
    # vertex sorok keresése
    for line in content.split('\n'):
        line = line.strip()
        if line.startswith('vertex'):
            parts = line.split()
            if len(parts) >= 4:
                x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
                vertices.append((x, y, z))
    return vertices

def analyze_vertices(vertices, name):
    """X szerint csoportosít, Y tartományokat ad meg"""
    groups = defaultdict(list)
    for x, y, z in vertices:
        groups[round(x, 1)].append(y)
    
    print(f"=== {name} ===")
    print(f"Összes csúcs: {len(vertices)}")
    print(f"X csoportok: {len(groups)}")
    
    # Rendezett X pozíciók
    sorted_x = sorted(groups.keys())
    
    # Fejlécek: Fog#, Definiált X, Talált X, Y_min, Y_max, Hossz, Diff
    print(f"{'#':>2}  {'Def_X':>7}  {'Tal_X':>7}  {'Y_min':>8}  {'Y_max':>8}  {'Hossz':>7}  {'Diff':>6}")
    
    for i, defined_x in enumerate(FOG_POZICIOK):
        # Legközelebbi talált X
        if sorted_x:
            closest_x = min(sorted_x, key=lambda v: abs(v - defined_x))
            ys = groups[closest_x]
            y_min, y_max = min(ys), max(ys)
            length = y_max - y_min
            diff = closest_x - defined_x
            print(f"{i+1:>2}  {defined_x:>7.1f}  {closest_x:>7.1f}  {y_min:>8.2f}  {y_max:>8.2f}  {length:>7.2f}  {diff:>+6.2f}")
        else:
            print(f"{i+1:>2}  {defined_x:>7.1f}  {'N/A':>7}  {'N/A':>8}  {'N/A':>8}  {'N/A':>7}  {'N/A':>6}")
    print()

if __name__ == '__main__':
    # Fésű (bináris)
    fesu_verts = read_binary_stl('fesu_kalkulalt_v2.stl')
    analyze_vertices(fesu_verts, 'FÉSŰ (fesu_kalkulalt_v2.stl)')
    
    # Henger (ASCII)
    henger_verts = read_ascii_stl('henger_tuskekkel_uju_v2.stl')
    analyze_vertices(henger_verts, 'HENGER (henger_tuskekkel_uju_v2.stl)')
    
    # Összehasonlítás fog-ház esetén
    print("=== ÖSSZEHASONLÍTÁS ===")
    fesu_groups = defaultdict(list)
    for x, y, z in fesu_verts:
        fesu_groups[round(x, 1)].append(y)
    henger_groups = defaultdict(list)
    for x, y, z in henger_verts:
        henger_groups[round(x, 1)].append(y)
    
    print(f"{'#':>2}  {'Def_X':>7}  {'Fésű_X':>7}  {'Fésű_hossz':>10}  {'Henger_X':>7}  {'Henger_hossz':>10}  {'X_diff':>7}  {'Hossz_diff':>10}")
    for i, defined_x in enumerate(FOG_POZICIOK):
        fesu_x = min(fesu_groups.keys(), key=lambda v: abs(v - defined_x)) if fesu_groups else None
        henger_x = min(henger_groups.keys(), key=lambda v: abs(v - defined_x)) if henger_groups else None
        
        fesu_len = max(fesu_groups[fesu_x]) - min(fesu_groups[fesu_x]) if fesu_x else 0
        henger_len = max(henger_groups[henger_x]) - min(henger_groups[henger_x]) if henger_x else 0
        
        x_diff = (fesu_x - henger_x) if (fesu_x and henger_x) else 0
        len_diff = fesu_len - henger_len
        
        print(f"{i+1:>2}  {defined_x:>7.1f}  {str(fesu_x):>7}  {fesu_len:>10.2f}  {str(henger_x):>7}  {henger_len:>10.2f}  {x_diff:>+7.2f}  {len_diff:>+10.2f}")
