def fut(p):
    cx = float(p.get('cel_x', 1))
    cy = float(p.get('cel_y', 1))
    cz = float(p.get('cel_z', 1))
    fx = float(p.get('forras_x', 1))
    fy = float(p.get('forras_y', 1))
    fz = float(p.get('forras_z', 1))
    if fx == 0 or fy == 0 or fz == 0:
        return {'hiba': 'forrás méret nullátlan kell legyen'}
    return {'x': cx / fx, 'y': cy / fy, 'z': cz / fz}