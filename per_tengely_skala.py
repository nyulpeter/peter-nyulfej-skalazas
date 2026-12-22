def fut(p):
    try:
        cel = [float(p.get("cel_x", 0)), float(p.get("cel_y", 0)), float(p.get("cel_z", 0))]
        forras = [float(p.get("forras_x", 0)), float(p.get("forras_y", 0)), float(p.get("forras_z", 0))]
        skala = []
        for c, f in zip(cel, forras):
            if f == 0:
                skala.append(None)
            else:
                skala.append(c / f)
        return {"skala_x": skala[0], "skala_y": skala[1], "skala_z": skala[2]}
    except Exception as e:
        return {"hiba": str(e)}