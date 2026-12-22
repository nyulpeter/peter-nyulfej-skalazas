import struct
import sys

def read_stl(filename):
    with open(filename, 'rb') as f:
        header = f.read(80)
        triangle_count = struct.unpack('<I', f.read(4))[0]
        triangles = []
        for _ in range(triangle_count):
            normal = struct.unpack('<3f', f.read(12))
            v1 = struct.unpack('<3f', f.read(12))
            v2 = struct.unpack('<3f', f.read(12))
            v3 = struct.unpack('<3f', f.read(12))
            attr = f.read(2)
            triangles.append((normal, v1, v2, v3, attr))
        return header, triangles

def write_stl(filename, header, triangles):
    with open(filename, 'wb') as f:
        f.write(header)
        f.write(struct.pack('<I', len(triangles)))
        for normal, v1, v2, v3, attr in triangles:
            f.write(struct.pack('<3f', *normal))
            f.write(struct.pack('<3f', *v1))
            f.write(struct.pack('<3f', *v2))
            f.write(struct.pack('<3f', *v3))
            f.write(attr)

def scale_stl(input_file, output_file, scale_x, scale_y, scale_z):
    header, triangles = read_stl(input_file)
    scaled = []
    for normal, v1, v2, v3, attr in triangles:
        v1_s = (v1[0] * scale_x, v1[1] * scale_y, v1[2] * scale_z)
        v2_s = (v2[0] * scale_x, v2[1] * scale_y, v2[2] * scale_z)
        v3_s = (v3[0] * scale_x, v3[1] * scale_y, v3[2] * scale_z)
        scaled.append((normal, v1_s, v2_s, v3_s, attr))
    write_stl(output_file, header, scaled)
    print(f'Skálázva: {len(triangles)} háromszög -> {output_file}')

if __name__ == '__main__':
    scale_stl('terv_722be496ea1b_ebaf1d.stl', 'nyulfej_fesu_v8_skalazva.stl', 12.423529411764706, 4.76, 0.62)
