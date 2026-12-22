import struct
fname = "nyulfej_v6_fesu_v8_mm.stl"
with open(fname, "rb") as f:
    data = f.read()
print("meret:", len(data), "bajt")
if len(data) < 84:
    print("Túl kicsi fájl")
    exit()
header = data[:80]
count = struct.unpack('<I', data[80:84])[0]
print("haromszogek:", count)
vertices = []
offset = 84
for i in range(count):
    if offset + 50 > len(data):
        break
    normal = struct.unpack('<fff', data[offset:offset+12])
    v1 = struct.unpack('<fff', data[offset+12:offset+24])
    v2 = struct.unpack('<fff', data[offset+24:offset+36])
    v3 = struct.unpack('<fff', data[offset+36:offset+48])
    attr = struct.unpack('<H', data[offset+48:offset+50])
    vertices.extend([v1, v2, v3])
    offset += 50
if vertices:
    xs = [v[0] for v in vertices]
    ys = [v[1] for v in vertices]
    zs = [v[2] for v in vertices]
    print("X:", min(xs), max(xs))
    print("Y:", min(ys), max(ys))
    print("Z:", min(zs), max(zs))
    print("X tartomany:", max(xs)-min(xs))
    print("Y tartomany:", max(ys)-min(ys))
    print("Z tartomany:", max(zs)-min(zs))