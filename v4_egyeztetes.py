import struct
import re
from collections import defaultdict

def read_vertices(filename):
    vertices = []
    with open(filename, 'rb') as f:
        data = f.read()
    if data.startswith(b'solid'):
        text = data.decode('utf-8', errors='ignore')
        for m in re.finditer(r'vertex\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)', text):
            vertices.append((float(m.group(1)), float(m.group(2)), float(m.group(3))))
    else:
        n = struct.unpack_from('<I', data, 80)[0]
        off = 84
        for _ in range(n):
            x,y,z = struct.unpack_from('<fff', data, off)
            vertices.append((x,y,z))
            off += 50
    return vertices

def group_by_x(vertices):
    groups = defaultdict(list)
    for x,y,z in vertices:
        groups[round(x,3)].append(y)
    return groups

fesu = read_vertices('fesu_kalkulalt_v2.stl')
heng = read_vertices('henger_tuskekkel_uju_v4.stl')
g1 = group_by_x(fesu)
g2 = group_by_x(heng)

print('Fesu X poziciok:', sorted(g1.keys()))
print('Heng X poziciok:', sorted(g2.keys()))

for x in sorted(set(g1.keys()) | set(g2.keys())):
    if x in g1 and x in g2:
        print(f'X={x}: fesu Y[{min(g1[x]):.2f},{max(g1[x]):.2f}] heng Y[{min(g2[x]):.2f},{max(g2[x]):.2f}]')
    elif x in g1:
        print(f'X={x}: CSAK FESU Y[{min(g1[x]):.2f},{max(g1[x]):.2f}]')
    else:
        print(f'X={x}: CSAK HENG Y[{min(g2[x]):.2f},{max(g2[x]):.2f}]')