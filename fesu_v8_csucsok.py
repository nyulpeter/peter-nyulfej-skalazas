import re

pts = []
with open('fesu_v8.stl') as f:
    for sor in f:
        m = re.match(r'\s*vertex\s+(\S+)\s+(\S+)\s+(\S+)', sor)
        if m:
            pts.append(tuple(float(v) for v in m.groups()))

near = [p for p in pts if abs(p[0] + 25.8) < 0.05]
print('X kozeli csucsok:', len(near))
for p in sorted(set(near), key=lambda p: p[1]):
    print(p)
