import struct

with open("nyulfej_v6_fesu_v8_mm.stl", "rb") as f:
    header = f.read(80)
    count_bytes = f.read(4)
    if len(count_bytes) < 4:
        print("Nem olvasható a háromszögszám")
        exit()
    count = struct.unpack("<I", count_bytes)[0]
    print(f"Háromszögek száma: {count}")
    
    min_x = min_y = min_z = float('inf')
    max_x = max_y = max_z = float('-inf')
    
    for _ in range(count):
        data = f.read(50)
        if len(data) < 50:
            break
        normal_x, normal_y, normal_z, v1x, v1y, v1z, v2x, v2y, v2z, v3x, v3y, v3z = struct.unpack("<12f", data[:48])
        for vx, vy, vz in [(v1x, v1y, v1z), (v2x, v2y, v2z), (v3x, v3y, v3z)]:
            if vx < min_x: min_x = vx
            if vx > max_x: max_x = vx
            if vy < min_y: min_y = vy
            if vy > max_y: max_y = vy
            if vz < min_z: min_z = vz
            if vz > max_z: max_z = vz
        f.read(2)
    
    print(f"X: {min_x:.3f} ... {max_x:.3f} (szélesség: {max_x - min_x:.3f})")
    print(f"Y: {min_y:.3f} ... {max_y:.3f} (mélység: {max_y - min_y:.3f})")
    print(f"Z: {min_z:.3f} ... {max_z:.3f} (magasság: {max_z - min_z:.3f})")