# analisis_msd.py  (Fisica Experimental III, movimiento browniano)
# Version en Python de analisis_msd.m: desplazamiento cuadratico medio,
# deriva, D y kB a partir de la tabla de trayectorias.
# Uso: python analisis_msd.py video1_tr.csv
import sys
import numpy as np
import matplotlib.pyplot as plt

# Datos del experimento (sustituir por los propios)
esc = 0.150      # um por pixel (Parte 1)
fps = 20         # fotogramas por segundo
T = 295.2        # K
eta = 0.954e-3   # Pa s, agua a esa temperatura
a = 0.50e-6      # m, radio de las esferas

fichero = sys.argv[1] if len(sys.argv) > 1 else 'prueba_tr.csv'
tr = np.genfromtxt(fichero, delimiter=',', skip_header=1)

nmax = round(fps)                    # retardo maximo: 1 s
s2 = np.zeros(nmax)
N = np.zeros(nmax)
sx = sy = 0.0
d1 = []
for i in np.unique(tr[:, 3]):
    q = tr[tr[:, 3] == i]
    q = q[np.argsort(q[:, 2])]
    if len(q) < 10:
        continue                      # cortas: fuera
    x, y = q[:, 0] * esc, q[:, 1] * esc
    if np.std(x, ddof=1) + np.std(y, ddof=1) < 0.1:
        continue                      # inmoviles
    for n in range(1, min(nmax, len(x) - 1) + 1):
        dx = x[n:] - x[:-n]
        dy = y[n:] - y[:-n]
        s2[n - 1] += np.sum(dx**2 + dy**2)
        N[n - 1] += len(dx)
        if n == 1:
            sx += dx.sum()
            sy += dy.sum()
            d1.append(dx)
d1 = np.concatenate(d1)
tau = np.arange(1, nmax + 1) / fps
msd = s2 / N                          # um^2

# Deriva: velocidad media de todas las esferas
vx, vy = sx / N[0] * fps, sy / N[0] * fps   # um/s
msd = msd - (vx**2 + vy**2) * tau**2

# Recta en los retardos cortos: msd = 4*D*tau + b
k = tau <= 0.5
p = np.polyfit(tau[k], msd[k], 1)
D = p[0] / 4                          # um^2/s
kB = 6 * np.pi * eta * a * D * 1e-12 / T
print(f'D = {D:.3f} um^2/s, b = {p[1]:.4f} um^2')
print(f'v = ({vx:.2f}, {vy:.2f}) um/s')
print(f'kB = {kB:.3e} J/K')
print(f'N(1) = {int(N[0])} desplazamientos')

plt.figure()
plt.plot(tau, msd, 'o', tau, np.polyval(p, tau), '-')
plt.xlabel('tau (s)')
plt.ylabel('<Delta r^2> (um^2)')

# Histograma de desplazamientos a un fotograma
plt.figure()
plt.hist(d1, bins=50, density=True)
s = np.std(d1)
u = np.linspace(-5 * s, 5 * s, 200)
plt.plot(u, np.exp(-u**2 / (2 * s**2)) / (s * np.sqrt(2 * np.pi)))
plt.xlabel('Delta x (um)')
plt.show()
