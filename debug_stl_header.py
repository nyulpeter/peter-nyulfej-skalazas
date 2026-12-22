import struct

with open('nyulfej_v6_fesu_v8_mm.stl', 'rb') as f:
    data = f.read()

print(f'Fájl mérete: {len(data)} bájt')
print(f'Előző 100 bájt hex: {data[:100].hex()}')
print(f'Header (80 bájt): {data[:80]}')

# Háromszög szám az 80-83. bájtban (little-endian uint32)
if len(data) >= 84:
    triangle_count = struct.unpack('<I', data[80:84])[0]
    print(f'Háromszög szám (80-83. bájt): {triangle_count}')
    print(f'Várható méret: {80 + 4 + triangle_count * 50} bájt')
else:
    print('Fájl túl rövid a fejléchez')
