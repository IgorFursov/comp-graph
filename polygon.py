import math
from itertools import count

import numpy as np
from PIL import Image, ImageOps
from lab1 import  draw_line6

Img_mat = np.zeros((2000, 2000, 3), dtype=np.uint8)

#s = 'v 0.1 0.2 0.3'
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


for i in range(0,len(f)):
    print(f[i])
    x0 = int(8000 * v[int(f[i][0]) - 1][0] + 1000)
    y0 = int(8000 * v[int(f[i][0]) - 1][1] + 1000)
    x1 = int(8000 * v[int(f[i][1]) - 1][0] + 1000)
    y1 = int(8000 * v[int(f[i][1]) - 1][1] + 1000)
    x2 = int(8000 * v[int(f[i][2]) - 1][0] + 1000)
    y2 = int(8000 * v[int(f[i][2]) - 1][1] + 1000)
    color = (0, 0, 255)
    draw_line6(Img_mat, x0, y0, x1, y1, color)
    draw_line6(Img_mat, x0, y0, x2, y2, color)
    draw_line6(Img_mat, x1, y1, x2, y2, color)

img = Image.fromarray(Img_mat, mode='RGB')
img = ImageOps.flip(img)
img.save('img.png')
img.show()