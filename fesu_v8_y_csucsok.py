import re

pts = []
for sor in open('fesu_v8.stl'):
    m = re.match(r'\s*vertex\s+(\S+)\s+(\S+)\s+(\S+)', sor)
    if m:
        pts.append(tuple(float(v) for v in m.groups()))

ki = sorted(set(p for p in pts if p[1] < -25.9))
for p in ki:
    print(p)
print('db', len(ki))
