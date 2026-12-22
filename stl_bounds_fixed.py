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
            # normal vector (12 bytes)
            f.read(12)
            # vertex 1 (12 bytes)
            v1 = struct.unpack('<fff', f.read(12))
            # vertex 2 (12 bytes)
            v2 = struct.unpack('<fff', f.read(12))
            # vertex 3 (12 bytes)
            v3 = struct.unpack('<fff', f.read(12))
            # attribute byte count (2 bytes)
            f.read(2)
            
            for v in [v1, v2, v3]:
                x, y, z = v
                if x < min_x: min_x = x
                if x > max_x: max_x = x
                if y < min_y: min_y = y
                if y > max_y: max_y = y
                if z < min_z: min_z = z
                if z > max_z: max_z = z
        
        return {
            'triangles': triangle_count,
            'min_x': min_x, 'max_x': max_x,
            'min_y': min_y, 'max_y': max_y,
            'min_z': min_z, 'max_z': max_z,
            'size_x': max_x - min_x,
            'size_y': max_y - min_y,
            'size_z': max_z - min_z
        }

if __name__ == '__main__':
    filename = 'terv_722be496ea1b_ebaf1d.stl'
    bounds = read_stl_bounds(filename)
    print(f'Háromszögek: {bounds["triangles"]}')
    print(f'X: {bounds["min_x"]:.3f} ... {bounds["max_x"]:.3f} (szélesség: {bounds["size_x"]:.3f})')
    print(f'Y: {bounds["min_y"]:.3f} ... {bounds["max_y"]:.3f} (mélység: {bounds["size_y"]:.3f})')
    print(f'Z: {bounds["min_z"]:.3f} ... {bounds["max_z"]:.3f} (magasság: {bounds["size_z"]:.3f})')
    
    # Célméretek fesu_v8: 52.8 x 19.04 x 1.7 mm
    target_x = 52.8
    target_y = 19.04
    target_z = 1.7
    
    scale_x = target_x / bounds['size_x'] if bounds['size_x'] > 0 else 0
    scale_y = target_y / bounds['size_y'] if bounds['size_y'] > 0 else 0
    scale_z = target_z / bounds['size_z'] if bounds['size_z'] > 0 else 0
    
    print(f'\nSkálázási tényezők:')
    print(f'scale_x = {scale_x:.6f}')
    print(f'scale_y = {scale_y:.6f}')
    print(f'scale_z = {scale_z:.6f}')