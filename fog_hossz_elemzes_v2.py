import struct
import sys
from collections import defaultdict

def read_stl_vertices(filename):
    with open(filename, 'rb') as f:
        header = f.read(80)
        tri_count_bytes = f.read(4)
        if len(tri_count_bytes) < 4:
            print('Fájl túl rövid')
            return
        tri_count = struct.unpack('<I', tri_count_bytes)[0]
        print(f'Háromszögek száma: {tri_count}')
        
        x_groups = defaultdict(list)
        
        for i in range(tri_count):
            data = f.read(50)
            if len(data) < 50:
                break
            # 12 byte normal + 3*12 byte vertex + 2 byte attr
            # vertices: 9 floats, little-endian
            floats = struct.unpack('<9f', data[12:48])
            # 3 vertices, each has x,y,z
            for v in range(3):
                x = floats[v*3]
                y = floats[v*3 + 1]
                z = floats[v*3 + 2]
                # kerekítés 3 tizedesjegyre csoportosításhoz
                x_key = round(x, 3)
                x_groups[x_key].append(y)
        
        print(f'X csoportok száma: {len(x_groups)}')
        print('\nFogankénti Y tartományok:')
        lengths = []
        for x in sorted(x_groups.keys()):
            ys = x_groups[x]
            y_min = min(ys)
            y_max = max(ys)
            length = y_max - y_min
            if length > 0.1:  # csak érdemi fogak
                lengths.append(length)
                print(f'  X={x:.3f}: Y_min={y_min:.3f}, Y_max={y_max:.3f}, hossz={length:.3f} mm, csúcsok={len(ys)}')
        
        if lengths:
            print(f'\nÁtlag foghossz: {sum(lengths)/len(lengths):.3f} mm')
            print(f'Min foghossz: {min(lengths):.3f} mm')
            print(f'Max foghossz: {max(lengths):.3f} mm')
        else:
            print('Nem találtam érdemi fogakat')

if __name__ == '__main__':
    read_stl_vertices('fesu_v8.stl')