import numpy as np
from PIL import Image, ImageOps
from random import randint
from lab2 import barycentric_coordinates

def normal(x0, y0, z0, x1, y1, z1, x2, y2, z2):
    v1 = np.array([x1-x2, y1-y2, z1-z2])
    v2 = np.array([x1-x0, y1-y0, z1-z0])
    return np.cross(v1, v2)

def cosine(x0, y0, z0, x1, y1, z1, x2, y2, z2):
    n = normal(x0, y0, z0, x1, y1, z1, x2, y2, z2)

    l = np.array([0, 0, 1])
    return np.dot(n, l)/np.linalg.norm(n)

def draw_triangle(img, x0, y0, z0, x1, y1, z1, x2, y2, z2, zbuf): #, color):
    if cosine(x0, y0, z0, x1, y1, z1, x2, y2, z2) >= 0: return

    xmin = min(x0, x1, x2)
    xmax = max(x0, x1, x2)
    ymin = min(y0, y1, y2)
    ymax = max(y0, y1, y2)
    if xmin < 0: xmin = 0
    if ymin < 0: ymin = 0

    color = (-255 * cosine(x0, y0, z0, x1, y1, z1, x2, y2, z2), 0, 0)

    for y in range(int(ymin), int(ymax) + 1):
        for x in range(int(xmin), int(xmax) + 1):
                lambda0, lambda1, lambda2 = barycentric_coordinates(x, y, x0, y0, x1, y1, x2, y2)
                if lambda0 >= 0.0 and lambda1 >= 0.0 and lambda2 >= 0.0:
                    z = lambda0 * z0 + lambda1 * z1 + lambda2 * z2
                    if zbuf[x][y] >= z:
                        zbuf[x][y] = z
                        img[y][x] = color



Img_mat = np.zeros((2000, 2000, 3), dtype=np.uint8)
#sp = ['v', '0.1', '0.2', '0.3']
file = open('model_1.obj')
v = []
f = []

for s in file:
    sp = s.split()
    if sp[0] == 'v':
        v.append([float(sp[1]), float(sp[2]), float(sp[3])])
    elif sp[0] == 'f':

        f.append([sp[1].split('/')[0], sp[2].split('/')[0], sp[3].split('/')[0]])


zbuf = np.zeros([2000, 2000])
for i in range(2000):
    for range2001 in range(2000):
        zbuf[i][range2001] = 100000000000000.0

for i in range(0,len(f)):
    #print(f[i])
    x0 = (8000 * v[int(f[i][0]) - 1][0] + 1000)
    y0 = (8000 * v[int(f[i][0]) - 1][1] + 1000)
    z0 = (8000 * v[int(f[i][0]) - 1][2] + 1000)
    x1 = (8000 * v[int(f[i][1]) - 1][0] + 1000)
    y1 = (8000 * v[int(f[i][1]) - 1][1] + 1000)
    z1 = (8000 * v[int(f[i][1]) - 1][2] + 1000)
    x2 = (8000 * v[int(f[i][2]) - 1][0] + 1000)
    y2 = (8000 * v[int(f[i][2]) - 1][1] + 1000)
    z2 = (8000 * v[int(f[i][2]) - 1][2] + 1000)
    color = (0, 0, 255)
    draw_triangle(Img_mat, x0, y0, z0, x1, y1, z1, x2, y2, z2, zbuf) #, color)


img = Image.fromarray(Img_mat, mode='RGB')
img = ImageOps.flip(img)
img.save('img.png')
img.show()