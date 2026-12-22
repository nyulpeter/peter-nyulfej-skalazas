import struct
import re
from collections import defaultdict

# A fésű fogainak definiált X pozíciói (25 fog)
FOG_POZICIOK = [
    -18.6, -17.4, -17.1, -15.9, -15.6, -14.4, -14.1, -12.9, -12.6, -11.4,
    -11.1, -9.9, -9.6, -8.4, -8.1, -6.9, -6.6, -5.4, -5.1, -3.9,
    -3.6, -2.4, -2.1, -0.9, -0.6
]

FOG_HOSSZAK = [
    18.94, 18.94, 18.40, 18.40, 17.88, 17.88, 17.37, 17.37, 16.87, 16.87,
    16.39, 16.39, 15.93, 15.93, 15.47, 15.47, 15.03, 15.03, 14.60, 14.60,
    14.19, 14.19, 13.79, 13.79, 13.41
]

def read_vertices(filename):
    vertices = []
    # Előbb megpróbáljuk ASCII-ként olvasni
    try:
        with open(filename, 'r') as f:
            content = f.read()
            if content.startswith('solid'):
                # ASCII STL
                pattern = r'vertex\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)'
                matches = re.findall(pattern, content)
                for m in matches:
                    vertices.append((float(m[0]), float(m[1]), float(m[2])))
                return vertices
    except UnicodeDecodeError:
        pass
    # Ha nem ASCII, akkor bináris
    with open(filename, 'rb') as f:
        f.read(80)  # header
        triangle_count = struct.unpack('<I', f.read(4))[0]
        for _ in range(triangle_count):
            f.read(12)  # normal
            for _ in range(3):
                x, y, z = struct.unpack('<fff', f.read(12))
                vertices.append((x, y, z))
            f.read(2)  # attribute
    return vertices

def group_by_x(vertices, tolerance=0.15):
    """X koordináta szerint csoportosít, tolerance-on belül összevonva."""
    groups = defaultdict(list)
    for x, y, z in vertices:
        found = False
        for gx in groups:
            if abs(x - gx) < tolerance:
                groups[gx].append((x, y, z))
                found = True
                break
        if not found:
            groups[x].append((x, y, z))
    return groups

def analyze_stl(filename, label):
    vertices = read_vertices(filename)
    groups = group_by_x(vertices)
    print(f"=== {label} ({filename}) ===")
    print(f"Összes csúcs: {len(vertices)}")
    print(f"X csoportok: {len(groups)}")
    print()
    results = []
    for i, (def_x, expected_len) in enumerate(zip(FOG_POZICIOK, FOG_HOSSZAK)):
        # Keressük a legközelebbi csoportot
        best_gx = None
        best_diff = float('inf')
        for gx in groups:
            diff = abs(gx - def_x)
            if diff < best_diff:
                best_diff = diff
                best_gx = gx
        if best_gx is not None and best_diff < 0.5:
            ys = [v[1] for v in groups[best_gx]]
            y_min = min(ys)
            y_max = max(ys)
            length = y_max - y_min
            diff = length - expected_len
            status = "OK" if abs(diff) < 0.1 else f"DIFF {diff:+.2f}"
            print(f"  {i+1:2d}  Def:{def_x:6.1f}  Tal:{best_gx:6.2f}  Y[{y_min:6.2f},{y_max:6.2f}]  Hossz:{length:6.2f}  Várt:{expected_len:5.2f}  {status}")
            results.append((def_x, best_gx, y_min, y_max, length, expected_len, diff))
        else:
            print(f"  {i+1:2d}  Def:{def_x:6.1f}  NINCS CSOPORT (legközelebbi diff: {best_diff:.2f})")
            results.append(None)
    print()
    return results

if __name__ == "__main__":
    fesu_results = analyze_stl("fesu_kalkulalt_v3.stl", "FÉSŰ")
    henger_results = analyze_stl("henger_tuskekkel_uju_v4.stl", "HENGER TÜSKÉK")
    
    print("=== ÖSSZEHASONLÍTÁS ===")
    for i in range(len(FOG_POZICIOK)):
        fr = fesu_results[i]
        hr = henger_results[i]
        if fr and hr:
            fx, fgx, fymin, fymax, flen, fexp, fdiff = fr
            hx, hgx, hymin, hymax, hlen, hexp, hdiff = hr
            x_diff = abs(fgx - hgx)
            y_overlap = max(0, min(fymax, hymax) - max(fymin, hymin))
            print(f"  {i+1:2d}  FogX:{fgx:6.2f}  TüskeX:{hgx:6.2f}  dX:{x_diff:.2f}  Y-átfedés:{y_overlap:.2f}")