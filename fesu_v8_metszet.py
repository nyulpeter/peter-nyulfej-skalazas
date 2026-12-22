import re

pts = []
for sor in open('fesu_v8.stl'):
    m = re.match(r'\s*vertex\s+(\S+)\s+(\S+)\s+(\S+)', sor)
    if m:
        pts.append(tuple(float(v) for v in m.groups()))

sel = [p for p in pts if abs(p[0] + 25.8) < 0.05]
print('csucsok X=-25.8 kornyeken:', len(sel))
for x, y, z in sorted(set(sel), key=lambda p: (p[1], p[2])):
    print(x, y, z)
