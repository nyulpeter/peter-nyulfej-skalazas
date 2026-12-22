import struct

with open('nyulfej_v6_fesu_v8_mm.stl', 'rb') as f:
    header = f.read(80)
    count_bytes = f.read(4)
    n = struct.unpack('<I', count_bytes)[0]
    print(f'Háromszögek száma: {n}')
    
    min_x = min_y = min_z = float('inf')
    max_x = max_y = max_z = float('-inf')
    
    for i in range(n):
        data = f.read(50)
        if len(data) < 50:
            break
        # normal (12 bytes) + 3 vertices (36 bytes) + attribute (2 bytes)
        verts = struct.unpack('<9f', data[12:48])
        for j in range(0, 9, 3):
            x, y, z = verts[j], verts[j+1], verts[j+2]
            min_x = min(min_x, x)
            max_x = max(max_x, x)
            min_y = min(min_y, y)
            max_y = max(max_y, y)
            min_z = min(min_z, z)
            max_z = max(max_z, z)
    
    print(f'X: {min_x:.3f} ... {max_x:.3f} (szélesség: {max_x-min_x:.3f})')
    print(f'Y: {min_y:.3f} ... {max_y:.3f} (mélység: {max_y-min_y:.3f})')
    print(f'Z: {min_z:.3f} ... {max_z:.3f} (magasság: {max_z-min_z:.3f})')
    print(f'Cél: X=52.8, Y=19.04, Z=1.7')