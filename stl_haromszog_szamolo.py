import struct
def fut(p):
    fajl = p.get("fajl", "")
    with open(fajl, "rb") as f:
        data = f.read()
    if len(data) < 84:
        return 0
    return struct.unpack('<I', data[80:84])[0]