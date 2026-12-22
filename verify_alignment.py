import os, math

FX = [-25.2, -22.8, -20.4, -18.0, -15.6, -13.2, -10.8, -8.4, -6.0, -3.6, -1.2, 1.2, 3.6, 6.0, 8.4, 10.8, 13.2, 15.6, 18.0, 20.4, 22.8, 25.2]
HZ = 9.0  # a generátorból: HZ=R+2, R=7

def read_xyz(fn):
    pts = []
    with open(fn, 'r', errors='ignore') as f:
        for line in f:
            line = line.strip()
            if line.startswith('vertex'):
                p = line.split()
                if len(p) >= 4:
                    try:
                        pts.append((float(p[1]), float(p[2]), float(p[3])))
                    except:
                        pass
    return pts

def near_x(pts, tx, tol=0.65):
    return [q for q in pts if abs(q[0] - tx) <= tol]

def fut(p):
    henger_fn = 'henger_tuskekkel_v8.stl'
    fesu_fn = 'fesu_v8.stl'
    if not os.path.exists(henger_fn) or not os.path.exists(fesu_fn):
        return {'hiba': 'STL fajlok hianyoznak'}
    hp = read_xyz(henger_fn)
    fp = read_xyz(fesu_fn)
    hz0 = float(p.get('hz', HZ))
    out = []
    for tx in FX:
        hc = near_x(hp, tx)
        fc = near_x(fp, tx)
        if not hc or not fc:
            out.append({'x': tx, 'ok': False, 'ok_ok': 'nincs pont'})
            continue
        # tüske legtávolabbi pontja a tengelytől (Y=0, Z=hz0)
        rmax = max(math.hypot(q[1], q[2] - hz0) for q in hc)
        rfog = round(min(math.hypot(q[1], q[2] - hz0) for q in fc if abs(q[1]) > 5), 2)
        dx = abs(sum(q[0] for q in hc)/len(hc) - sum(q[0] for q in fc)/len(fc))
        out.append({'x': tx, 'tuske_sugar': round(rmax, 2), 'fog_tavolsag': round(rfog, 2), 'dr': round(abs(rmax - rfog), 2), 'dx': round(dx, 2), 'ok': dx <= 0.8})
    return {'osszes_ok': all(o['ok'] for o in out), 'eredmenyek': out}

if __name__ == '__main__':
    print(fut({}))
