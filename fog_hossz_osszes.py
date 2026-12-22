from collections import defaultdict

# A fesu_v8.stl Z=8.7 szintjén, X szerint (0.1 mm-re kerekítve) összegyűjti a csúcsok Y értékeit.
# Kiírja az oszloponkénti Y-tartományt, és megszámolja a különböző hosszúságokat.

FAJL = "fesu_v8.stl"
Z_SZINT = 8.7

oszlopok = defaultdict(list)
with open(FAJL, encoding='utf-8', errors='ignore') as f:
    for sor in f:
        s = sor.strip()
        if s.startswith('vertex'):
            _, x, y, z = s.split()
            if abs(float(z) - Z_SZINT) < 0.05:
                oszlopok[round(float(x), 1)].append(float(y))

hosszak = []
for x in sorted(oszlopok):
    ys = oszlopok[x]
    tart = round(max(ys) - min(ys), 2)
    hosszak.append((x, tart))
    print(f'X={x:6.1f}  Ymin={min(ys):8.2f}  Ymax={max(ys):8.2f}  tartomany={tart:6.2f}')

kulonbozo = sorted(set(t for _, t in hosszak))
print('oszlopok szama:', len(hosszak))
print('kulonbozo tartomanyok szama:', len(kulonbozo))
print('tartomanyok:', kulonbozo)
