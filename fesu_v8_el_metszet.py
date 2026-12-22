import re

tris = []
cur = []
for sor in open('fesu_v8.stl'):
    m = re.match(r'\s*vertex\s+(\S+)\s+(\S+)\s+(\S+)', sor)
    if m:
        cur.append(tuple(float(v) for v in m.groups()))
    if len(cur) == 3:
        tris.append(cur)
        cur = []

x0 = -25.8
ys = []
for t in tris:
    for i in range(3):
        a = t[i]
        b = t[(i + 1) % 3]
        if abs(a[0] - x0) < 1e-6:
            ys.append(a[1])
        if (a[0] - x0) * (b[0] - x0) < 0:
            s = (x0 - a[0]) / (b[0] - a[0])
            ys.append(a[1] + s * (b[1] - a[1]))

print('metszespontok:', len(ys))
print('Ymin:', round(min(ys), 4))
print('Ymax:', round(max(ys), 4))
print('hossz:', round(max(ys) - min(ys), 4))
