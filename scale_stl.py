import struct

input_path = 'nyulfej_full.stl'
output_path = 'nyulfej_skalazott.stl'
scale_x = 17.599999999999998
scale_y = 4.231111111111111
scale_z = 0.6181818181818182

with open(input_path, 'rb') as f:
    data = f.read()

header = data[:80]
count = struct.unpack('<I', data[80:84])[0]

out = bytearray()
out += header
out += struct.pack('<I', count)

offset = 84
for _ in range(count):
    block = data[offset:offset + 50]
    floats = struct.unpack('<12f', block[:48])
    scaled = list(floats[:3])
    for i in range(3):
        base = 3 + i * 3
        scaled.append(floats[base] * scale_x)
        scaled.append(floats[base + 1] * scale_y)
        scaled.append(floats[base + 2] * scale_z)
    out += struct.pack('<12f', *scaled)
    out += block[48:50]
    offset += 50

with open(output_path, 'wb') as f:
    f.write(out)

print("Kész:", count, "háromszög")