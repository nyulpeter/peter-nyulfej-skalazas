import struct
import sys

def scale_stl(input_file, output_file, scale_x, scale_y, scale_z):
    with open(input_file, "rb") as f:
        header = f.read(80)
        count_bytes = f.read(4)
        if len(count_bytes) < 4:
            print("Hiba: nem olvasható a háromszögszám")
            return
        tri_count = struct.unpack("<I", count_bytes)[0]
        print(f"Háromszögek száma: {tri_count}")
        
        triangles = []
        for i in range(tri_count):
            data = f.read(50)
            if len(data) < 50:
                break
            normal_x, normal_y, normal_z = struct.unpack("<fff", data[0:12])
            v1x, v1y, v1z = struct.unpack("<fff", data[12:24])
            v2x, v2y, v2z = struct.unpack("<fff", data[24:36])
            v3x, v3y, v3z = struct.unpack("<fff", data[36:48])
            attr = data[48:50]
            
            v1x *= scale_x; v1y *= scale_y; v1z *= scale_z
            v2x *= scale_x; v2y *= scale_y; v2z *= scale_z
            v3x *= scale_x; v3y *= scale_y; v3z *= scale_z
            
            triangles.append((normal_x, normal_y, normal_z, v1x, v1y, v1z, v2x, v2y, v2z, v3x, v3y, v3z, attr))
    
    with open(output_file, "wb") as f:
        f.write(header)
        f.write(struct.pack("<I", tri_count))
        for t in triangles:
            f.write(struct.pack("<12f", t[0], t[1], t[2], t[3], t[4], t[5], t[6], t[7], t[8], t[9], t[10], t[11]))
            f.write(t[12])
    print(f"Kész: {output_file}")

if __name__ == "__main__":
    scale_stl("nyulfej_finomitott_v5.stl", "nyulfej_fesu_v8_meret.stl", 0.0165, 0.0025387, 0.0010303)