import re
from collections import Counter

def fog_hossz(fn):
    z_csucsok = {8.7: [], 10.4: []}
    for sor in open(fn, encoding='utf-8', errors='ignore'):
        s = sor.strip()
        if s.startswith('vertex'):
            parts = s.split()
            x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
            if z == 8.7 or z == 10.4:
                z_csucsok[z].append(y)
    
    for z in [8.7, 10.4]:
        ys = z_csucsok[z]
        print(f'Z={z}: {len(ys)} csúcs, Y min={min(ys):.2f}, max={max(ys):.2f}, tartomány={max(ys)-min(ys):.2f}')
        # Y hisztogram 0.5 mm-es binokban
        bins = {}
        for y in ys:
            b = round(y * 2) / 2  # 0.5 mm felbontás
            bins[b] = bins.get(b, 0) + 1
        for b in sorted(bins.keys()):
            print(f'  Y={b:.1f}: {bins[b]} csúcs')
    
    # A fogak valószínűleg a negativabb Y-ban vannak
    # Keressük meg, hol van a legnagyobb sűrűség
    for z in [8.7, 10.4]:
        ys = z_csucsok[z]
        # Legkisebb Y értékek (fogak teteje)
        sorted_ys = sorted(ys)
        print(f'Z={z} legkisebb 20 Y: {sorted_ys[:20]}')
        print(f'Z={z} legnagyobb 20 Y: {sorted_ys[-20:]}')

fog_hossz('fesu_v8.stl')