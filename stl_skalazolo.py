import struct
def fut(p):
    fajl = p.get('fajl', '')
    kimenet = p.get('kimenet', 'skalazott.stl')
    sx = float(p.get('scale_x', 1))
    sy = float(p.get('scale_y', 1))
    sz = float(p.get('scale_z', 1))
    with open(fajl, 'rb') as f:
        data = f.read()
    header = data[:80]
    count = struct.unpack('<I', data[80:84])[0]
    out = bytearray()
    out += header
    out += struct.pack('<I', count)
    pos = 84
    for _ in range(count):
        block = data[pos:pos+50]
        floats = struct.unpack('<12f', block[:48])
        scaled = []
        for i in range(0, 12, 3):
            scaled.append(floats[i] * sx)
            scaled.append(floats[i+1] * sy)
            scaled.append(floats[i+2] * sz)
        out += struct.pack('<12f', *scaled)
        out += block[48:50]
        pos += 50
    with open(kimenet, 'wb') as f:
        f.write(out)
    return {'haromszogek': count}