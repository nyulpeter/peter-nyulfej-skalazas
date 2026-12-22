import struct
import sys

def read_stl_bounds(filename):
    with open(filename, 'rb') as f:
        header = f.read(80)
        triangle_count = struct.unpack('<I', f.read(4))[0]
        
        min_x = float('inf')
        max_x = float('-inf')
        min_y = float('inf')
        max_y = float('-inf')
        min_z = float('inf')
        max_z = float('-inf')
        
        for _ in range(triangle_count):
            f.read(12)  # normal vector
            for _ in range(3):  # 3 vertices
                x, y, z = struct.unpack('<fff', f.read(12))
                min_x = min(min_x, x)
                max_x = max(max_x, x)
                min_y = min(min_y, y)
                max_y = max(max_y, y)
                min_z = min(min_z, z)
                max_z = max(max_z, z)
            f.read(2)  # attribute byte count
        
        return {
            'triangles': triangle_count,
            'min_x': min_x, 'max_x': max_x, 'width': max_x - min_x,
            'min_y': min_y, 'max_y': max_y, 'depth': max_y - min_y,
            'min_z': min_z, 'max_z': max_z, 'height': max_z - min_z
        }

if __name__ == '__main__':
    bounds = read_stl_bounds('nyulfej_fesu_v8_skalazott.stl')
    print(f"Háromszögek: {bounds['triangles']}")
    print(f"X: {bounds['min_x']:.3f} ... {bounds['max_x']:.3f} (szélesség: {bounds['width']:.3f})")
    print(f"Y: {bounds['min_y']:.3f} ... {bounds['max_y']:.3f} (mélység: {bounds['depth']:.3f})")
    print(f"Z: {bounds['min_z']:.3f} ... {bounds['max_z']:.3f} (magasság: {bounds['height']:.3f})")
    print()
    print(f"Cél: 52.8 x 19.04 x 1.7")
    print(f"X hiba: {abs(bounds['width'] - 52.8):.3f} mm")
    print(f"Y hiba: {abs(bounds['depth'] - 19.04):.3f} mm")
    print(f"Z hiba: {abs(bounds['height'] - 1.7):.3f} mm")
