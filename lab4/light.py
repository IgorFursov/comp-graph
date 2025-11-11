from tkinter import Image

import numpy as np
from PIL import Image, ImageOps
from random import randint
from lab2.lab2 import barycentric_coordinates

# Вычисление нормали
def normal(x0, y0, z0, x1, y1, z1, x2, y2, z2):
    v1 = np.array([x1-x2, y1-y2, z1-z2])
    v2 = np.array([x1-x0, y1-y0, z1-z0])
    return np.cross(v1, v2)

# Вычисление косинуса
def cosine(x0, y0, z0, x1, y1, z1, x2, y2, z2):
    n = normal(x0, y0, z0, x1, y1, z1, x2, y2, z2)

    l = np.array([0, 0, 1])
    return np.dot(n, l)/np.linalg.norm(n)

# Отрисовка полигона
def draw_triangle(img, x0, y0, z0, x1, y1, z1, x2, y2, z2, I0, I1, I2, uv0, uv1, uv2, zbuf, cos_val): #, color):

    if cos_val >= 0:
        return

    xmin = min(x0, x1, x2)
    xmax = max(x0, x1, x2)
    ymin = min(y0, y1, y2)
    ymax = max(y0, y1, y2)
    if xmin < 0: xmin = 0
    if ymin < 0: ymin = 0
    color = (-255 * cos_val, 0, 0)

    for y in range(int(ymin), int(ymax) + 1):
        for x in range(int(xmin), int(xmax) + 1):
                lambda0, lambda1, lambda2 = barycentric_coordinates(x, y, x0, y0, x1, y1, x2, y2)
                if lambda0 >= 0.0 and lambda1 >= 0.0 and lambda2 >= 0.0:
                    z = lambda0 * z0 + lambda1 * z1 + lambda2 * z2
                    I =  - (lambda0 * I0 + lambda1 * I1 + lambda2 * I2)

                    u = lambda0 * uv0[0] + lambda1 * uv1[0] + lambda2 * uv2[0]
                    v = lambda0 * uv0[1] + lambda1 * uv1[1] + lambda2 * uv2[1]

                    final_color = texture[int(WIDTH_texture * (1 - v)), int(HEIGHT_texture * u)]

                    if zbuf[x][y] >= z:
                        zbuf[x][y] = z
                        img[y][x] = final_color * I

# Поворотная матрица
def rotate_matrix(alf, bet, gam):
    Rx = np.array([
        [1, 0, 0],
        [0, np.cos(alf), np.sin(alf)],
        [0, -np.sin(alf), np.cos(alf)]
    ])
    Ry = np.array([
        [np.cos(bet), 0, np.sin(bet)],
        [0, 1, 0],
        [-np.sin(bet), 0, np.cos(bet)]
    ])
    Rz = np.array([
        [np.cos(gam), np.sin(gam), 0],
        [-np.sin(gam), np.cos(gam), 0],
        [0, 0, 1]
    ])
    return Rx @ Ry @ Rz

Img_mat = np.zeros((2000, 2000, 3), dtype=np.uint8)
#sp = ['v', '0.1', '0.2', '0.3']
file = open('model_1.obj')
v = []
f = []
vt = []
f_vt = []

for s in file:
    sp = s.split()
    if sp[0] == 'v':
        v.append([float(sp[1]), float(sp[2]), float(sp[3])])
    elif sp[0] == 'f':
        f.append([sp[1].split('/')[0], sp[2].split('/')[0], sp[3].split('/')[0]])
        f_vt.append([sp[1].split('/')[1], sp[2].split('/')[1], sp[3].split('/')[1]])
    elif sp[0] == 'vt':
        vt.append([float(sp[1]), float(sp[2])])

texture = np.array(Image.open('bunny-atlas.jpg'))
WIDTH_texture = texture.shape[0]
HEIGHT_texture = texture.shape[1]

zbuf = np.zeros([2000, 2000])
for i in range(2000):
    for range2001 in range(2000):
        zbuf[i][range2001] = 100000000000000.0

scale = 8000
WIDTH, HEIGHT = 2000, 2000

tx, ty, tz = 0.0, -0.03, 1
alf, bet, gam = 0, -1, 0
R = rotate_matrix(alf, bet, gam)

v_fix = []
for top in v:
    top_array = np.array(top)
    v_transform = R @ top_array + np.array([tx, ty, tz])
    v_fix.append(v_transform)

poly_n = []
for k in range(len(f)):
    x0, y0, z0 = v_fix[int(f[k][0]) - 1]
    x1, y1, z1 = v_fix[int(f[k][1]) - 1]
    x2, y2, z2 = v_fix[int(f[k][2]) - 1]
    poly_n.append(normal(x0, y0, z0, x1, y1, z1, x2, y2, z2))

v_n = []
for i in range(len(v)): v_n.append(0)
for k in range(len(f)):
    v_n[int(f[k][0]) - 1] += poly_n[k]
    v_n[int(f[k][1]) - 1] += poly_n[k]
    v_n[int(f[k][2]) - 1] += poly_n[k]

for i in range(len(f)):
    x0, y0, z0 = v_fix[int(f[i][0]) - 1]
    x1, y1, z1 = v_fix[int(f[i][1]) - 1]
    x2, y2, z2 = v_fix[int(f[i][2]) - 1]

    x0_proj = scale * x0 / z0 + WIDTH / 2
    y0_proj = scale * y0 / z0 + HEIGHT / 2
    x1_proj = scale * x1 / z1 + WIDTH / 2
    y1_proj = scale * y1 / z1 + HEIGHT / 2
    x2_proj = scale * x2 / z2 + WIDTH / 2
    y2_proj = scale * y2 / z2 + HEIGHT / 2

    cos_val = cosine(x0, y0, z0, x1, y1, z1, x2, y2, z2)

    l = np.array([0, 0, 1])
    I0 = np.dot(v_n[int(f[i][0]) - 1], l) / np.linalg.norm(v_n[int(f[i][0]) - 1])
    I1 = np.dot(v_n[int(f[i][1]) - 1], l) / np.linalg.norm(v_n[int(f[i][1]) - 1])
    I2 = np.dot(v_n[int(f[i][2]) - 1], l) / np.linalg.norm(v_n[int(f[i][2]) - 1])

    uv0 = vt[int(f_vt[i][0]) - 1]
    uv1 = vt[int(f_vt[i][1]) - 1]
    uv2 = vt[int(f_vt[i][2]) - 1]

    draw_triangle(Img_mat, x0_proj, y0_proj, z0, x1_proj, y1_proj, z1,
                  x2_proj, y2_proj, z2, I0, I1, I2, uv0, uv1, uv2, zbuf, cos_val)

img = Image.fromarray(Img_mat, mode='RGB')
img = ImageOps.flip(img)
img.save('img.png')
img.show()