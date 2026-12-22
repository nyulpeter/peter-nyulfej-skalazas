import struct
import sys
from collections import defaultdict

def read_stl_vertices(filename):
    with open(filename, 'rb') as f:
        header = f.read(80)
        tri_count_bytes = f.read(4)
        if len(tri_count_bytes) < 4:
            return []
        tri_count = struct.unpack('<I', tri_count_bytes)[0]
        vertices = []
        for _ in range(tri_count):
            data = f.read(50)
            if len(data) < 50:
                break
            # normal (12 bytes) + 3 vertices (36 bytes) + attr (2 bytes)
            verts_data = data[12:48]
            v1 = struct.unpack('<fff', verts_data[0:12])
            v2 = struct.unpack('<fff', verts_data[12:24])
            v3 = struct.unpack('<fff', verts_data[24:36])
            vertices.extend([v1, v2, v3])
        return vertices

def group_by_x(vertices, tolerance=0.1):
    """X koordináták szerint csoportosít, foganként."""
    groups = defaultdict(list)
    for v in vertices:
        x = v[0]
        # találjuk a legközelebbi csoportot vagy újat hozunk létre
        found = False
        for gx in groups:
            if abs(x - gx) < tolerance:
                groups[gx].append(v)
                found = True
                break
        if not found:
            groups[x].append(v)
    return groups

def main():
    filename = 'fesu_v8.stl'
    vertices = read_stl_vertices(filename)
    print(f'Összes csúcs: {len(vertices)}')
    
    groups = group_by_x(vertices, tolerance=0.15)
    print(f'X csoportok száma: {len(groups)}')
    
    # Rendezzük X szerint
    sorted_groups = sorted(groups.items(), key=lambda x: x[0])
    
    print('\nFogankénti Y tartományok:')
    for i, (gx, verts) in enumerate(sorted_groups):
        ys = [v[1] for v in verts]
        y_min = min(ys)
        y_max = max(ys)
        y_range = y_max - y_min
        print(f'  Fog {i+1}: X={gx:.2f}, Y_min={y_min:.2f}, Y_max={y_max:.2f}, hossz={y_range:.2f} mm, csúcsok={len(verts)}')
    
    # Összefoglaló
    lengths = [max([v[1] for v in verts]) - min([v[1] for v in verts]) for _, verts in sorted_groups]
    print(f'\nÁtlag foghossz: {sum(lengths)/len(lengths):.2f} mm')
    print(f'Min foghossz: {min(lengths):.2f} mm')
    print(f'Max foghossz: {max(lengths):.2f} mm')

if __name__ == '__main__':
    main()