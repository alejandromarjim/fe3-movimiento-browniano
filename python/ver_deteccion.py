# ver_deteccion.py  (Fisica Experimental III, movimiento browniano)
# Version en Python de ver_deteccion.m: dibuja sobre un fotograma las
# posiciones detectadas y, en otra figura, todas las trayectorias.
# Sirve para elegir umbral, w y Lmax.
# Uso: python ver_deteccion.py video1.avi video1_tr.csv [fotograma]
import sys
import numpy as np
import cv2
import matplotlib.pyplot as plt

fichero = sys.argv[1] if len(sys.argv) > 1 else 'video1.avi'
tabla = sys.argv[2] if len(sys.argv) > 2 else fichero.rsplit('.', 1)[0] + '_tr.csv'
f = int(sys.argv[3]) if len(sys.argv) > 3 else 1   # fotograma (desde 1)

tr = np.genfromtxt(tabla, delimiter=',', skip_header=1)
v = cv2.VideoCapture(fichero)
v.set(cv2.CAP_PROP_POS_FRAMES, f - 1)
ok, frame = v.read()
v.release()
I = frame.astype(float).mean(axis=2)
q = tr[tr[:, 2] == f]

plt.figure()
plt.imshow(I, cmap='gray')
plt.plot(q[:, 0], q[:, 1], 'ro', mfc='none', ms=12)
plt.title(f'Fotograma {f}: {len(q)} esferas')

plt.figure()
for i in np.unique(tr[:, 3]):
    q = tr[tr[:, 3] == i]
    if len(q) >= 10:
        plt.plot(q[:, 0], q[:, 1], '-')
plt.gca().invert_yaxis()
plt.axis('equal')
plt.xlabel('x (pixeles)')
plt.ylabel('y (pixeles)')
plt.show()
