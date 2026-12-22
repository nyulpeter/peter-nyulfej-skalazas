import struct
from collections import defaultdict
def rd(fn):
    with open(fn,'rb') as f:
        f.read(84)
        g=defaultdict(list)
        while True:
            d=f.read(50)
            if len(d)<50: break
            v=struct.unpack('<12fH',d)
            x=round((v[3]+v[6]+v[9])/3,3)
            g[x].extend([v[4],v[7],v[10]])
    return g
a=rd('fesu_kalkulalt_v2.stl')
b=rd('henger_tuskekkel_uju_v2.stl')
for x in sorted(a):
    if x in b:
        print(x, min(a[x]), max(a[x]), min(b[x]), max(b[x]))