import os, glob, re
import math

def read_ascii_stl_vertices(filename):
    vertices = []
    with open(filename, 'r') as f:
        content = f.read()
    for line in content.split('\n'):
        line = line.strip()
        if line.startswith('vertex'):
            parts = line.split()
            if len(parts) == 4:
                x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
                vertices.append((x, y, z))
    return vertices

print('=== HENGER TÜSKÉK ===')
if os.path.exists('henger_tuskekkel.stl'):
    verts = read_ascii_stl_vertices('henger_tuskekkel.stl')
    print(f'Összes csúcs: {len(verts)}')
    # Z koordináták eloszlása
    z_vals = [v[2] for v in verts]
    z_min, z_max = min(z_vals), max(z_vals)
    print(f'Z tartomány: {z_min:.3f} ... {z_max:.3f}')
    # Histogram
    bins = {}
    for z in z_vals:
        b = round(z * 10) / 10  # 0.1 mm felbontás
        bins[b] = bins.get(b, 0) + 1
    print('Z eloszlás (top 20):')
    for z in sorted(bins.keys(), key=lambda k: -bins[k])[:20]:
        print(f'  Z={z:.1f}: {bins[z]} csúcs')
    # Y≈0 közelében lévő csúcsok (tüskék)
    tuske_kozel = [v for v in verts if abs(v[1]) < 0.5]
    print(f'Y≈0 csúcsok: {len(tuske_kozel)}')
    if tuske_kozel:
        tuske_z = [v[2] for v in tuske_kozel]
        print(f'Tüskék Z tartomány: {min(tuske_z):.3f} ... {max(tuske_z):.3f}')
        # X pozíciók Y≈0, Z a tüske csúcsán
        for v in tuske_kozel:
            if v[2] > max(tuske_z) - 0.5:
                print(f'  Tüske csúcs: X={v[0]:.3f}, Y={v[1]:.3f}, Z={v[2]:.3f}')

print('\n=== FÉSŰ FOGAK ===')
if os.path.exists('fesu.stl'):
    verts = read_ascii_stl_vertices('fesu.stl')
    print(f'Összes csúcs: {len(verts)}')
    z_vals = [v[2] for v in verts]
    z_min, z_max = min(z_vals), max(z_vals)
    print(f'Z tartomány: {z_min:.3f} ... {z_max:.3f}')
    bins = {}
    for z in z_vals:
        b = round(z * 10) / 10
        bins[b] = bins.get(b, 0) + 1
    print('Z eloszlás (top 20):')
    for z in sorted(bins.keys(), key=lambda k: -bins[k])[:20]:
        print(f'  Z={z:.1f}: {bins[z]} csúcs')
    # Fogak: magas Z értékek, keskeny X tartomány
    fogak_kozel = [v for v in verts if v[2] > z_max - 2.0]
    print(f'Z > {z_max-2:.1f} csúcsok: {len(fogak_kozel)}')
    if fogak_kozel:
        x_vals = [v[0] for v in fogak_kozel]
        print(f'Fogak X tartomány: {min(x_vals):.3f} ... {max(x_vals):.3f}')
        # Egyedi X pozíciók (fogak środra)
        x_rounded = sorted(set(round(v[0], 1) for v in fogak_kozel))
        print(f'Fogak X pozíciók (kerekítve): {x_rounded}')
