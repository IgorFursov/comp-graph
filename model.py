import math
from itertools import count

import numpy as np
from PIL import Image, ImageOps

Img_mat = np.zeros((2000, 2000, 3), dtype=np.uint8)

#s = 'v 0.1 0.2 0.3'
#sp = ['v', '0.1', '0.2', '0.3']
file = open('model_1.obj')
v = []

for s in file:
    sp = s.split()
    if sp[0] == 'v':
        v.append([float(sp[1]), float(sp[2]), float(sp[3])])

for i in range(0,len(v)):
    Img_mat[int(8000 * v[i][1] + 1000), int(8000 * v[i][2] + 1000)] = [0, 0, 255]

img = Image.fromarray(Img_mat, mode='RGB')
img = ImageOps.flip(img)
img.save('img.png')
img.show()