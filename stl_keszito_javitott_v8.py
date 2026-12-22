# Zenedoboz STL generátor v8: henger és fésű külön fájlba
import math

def write_stl(fn, tris):
    with open(fn, 'w') as f:
        f.write('solid model' + chr(10))
        for tri in tris:
            (a,b,c)=tri
            f.write('facet normal 0 0 0' + chr(10))
            f.write(' outer loop' + chr(10))
            for v in (a,b,c):
                f.write(' vertex %f %f %f' % v + chr(10))
            f.write(' endloop' + chr(10))
            f.write('endfacet' + chr(10))
        f.write('endsolid model' + chr(10))

def box(x0,y0,z0,x1,y1,z1):
    p=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    faces=[(0,1,2),(0,2,3),(4,6,5),(4,7,6),(0,4,5),(0,5,1),(1,5,6),(1,6,2),(2,6,7),(2,7,3),(3,7,4),(3,4,0)]
    return [(p[a],p[b],p[c]) for (a,b,c) in faces]

R=7.0
TUSKE_H=1.2
HZ=R+2
N=22
PITCH=2.4
FX=[-(N-1)*PITCH/2 + i*PITCH for i in range(N)]
FTH=1.2
FOG=[18.94 - i*(12.03/21) for i in range(N)]

henger=[]
henger+=box(-R,-R,0,R,R,HZ)
for x in FX:
    henger+=box(x-TUSKE_H/2, -R, HZ, x+TUSKE_H/2, -R+0.2, HZ+TUSKE_H)

fesu=[]
for i,x in enumerate(FX):
    fesu+=box(x-FTH/2, -R - FOG[i], HZ+TUSKE_H-1.5, x+FTH/2, -R, HZ+TUSKE_H+0.2)

# fésű hátlap keret: összeköti a fogak alapját
frame_y0 = -R - max(FOG) - 0.1
frame_y1 = frame_y0 + 0.5
x_min = -(N-1)*PITCH/2 - FTH
x_max = (N-1)*PITCH/2 + FTH
z0 = HZ + TUSKE_H - 1.5
z1 = HZ + TUSKE_H + 0.2
fesu += box(x_min, frame_y0, z0, x_max, frame_y1, z1)

write_stl('henger_tuskekkel_v8.stl', henger)
write_stl('fesu_v8.stl', fesu)
print('Kész: henger_tuskekkel_v8.stl és fesu_v8.stl')
