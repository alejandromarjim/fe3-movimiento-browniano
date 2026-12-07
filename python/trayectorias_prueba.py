# trayectorias_prueba.py  (Fisica Experimental III, movimiento browniano)
# Version en Python de trayectorias_prueba.m: genera paseos aleatorios
# con D conocido para comprobar analisis_msd.py.
# Guarda prueba_tr.csv; despues ejecute:  python analisis_msd.py prueba_tr.csv
import numpy as np

D0, fps, esc = 0.45, 20, 0.150   # um^2/s, 1/s, um/px
np_, nf, sig = 50, 1000, 0.03    # trayectorias, fotogramas, error (um)
paso = np.sqrt(2 * D0 / fps)     # paso por eje (um)

rng = np.random.default_rng()
tr = []
for i in range(1, np_ + 1):
    x = np.cumsum(paso * rng.standard_normal(nf)) + sig * rng.standard_normal(nf)
    y = np.cumsum(paso * rng.standard_normal(nf)) + sig * rng.standard_normal(nf)
    tr.append(np.c_[x / esc, y / esc, np.arange(1, nf + 1), np.full(nf, i)])
tr = np.vstack(tr)
np.savetxt('prueba_tr.csv', tr, delimiter=',',
           fmt=['%.4f', '%.4f', '%d', '%d'],
           header='x,y,fotograma,id', comments='')
print('Guardado prueba_tr.csv')
