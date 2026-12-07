# seguimiento.py  (Fisica Experimental III, movimiento browniano)
# Version en Python de seguimiento.m: detecta y sigue las esferas de un
# video de microscopia.
#
# Uso desde la terminal:
#     python seguimiento.py video1.avi umbral w Lmax
# Guarda la tabla de trayectorias en video1_tr.csv, con las columnas
# x, y (pixeles), fotograma (desde 1) e id de la esfera.
#
# Uso desde Python:
#     from seguimiento import seguimiento
#     tr = seguimiento('video1.avi', umbral, w, Lmax)
import sys
import numpy as np
import cv2
from scipy.signal import fftconvolve
from scipy.ndimage import maximum_filter


def suaviza(A, g):
    # convolucion separable, con ceros fuera de la imagen (como conv2 'same')
    return fftconvolve(fftconvolve(A, g[None, :], mode='same'),
                       g[:, None], mode='same')


def seguimiento(fichero, umbral, w, Lmax):
    # umbral: contraste minimo (niveles de gris)
    # w: semianchura de la ventana (pixeles)
    # Lmax: salto maximo entre fotogramas (pixeles)
    # devuelve tr: [x y fotograma id], con x e y en pixeles
    v = cv2.VideoCapture(fichero)
    if not v.isOpened():
        raise IOError(f'No se puede abrir el video {fichero}')
    alto = int(v.get(cv2.CAP_PROP_FRAME_HEIGHT))
    ancho = int(v.get(cv2.CAP_PROP_FRAME_WIDTH))

    # 1) Filtros gaussianos: g suaviza y G estima el fondo
    u = np.arange(-w, w + 1)
    g = np.exp(-u**2 / (2 * (0.3 * w)**2))
    g /= g.sum()
    U = np.arange(-4 * w, 4 * w + 1)
    G = np.exp(-U**2 / (2 * (2 * w)**2))
    G /= G.sum()
    norma = suaviza(np.ones((alto, ancho)), G)
    dx, dy = np.meshgrid(u, u)

    filas = []
    xa = ya = np.array([])
    ida = np.array([], int)
    nid = 0
    f = 0
    while True:
        ok, frame = v.read()
        if not ok:
            break
        f += 1
        I = frame.astype(float).mean(axis=2) if frame.ndim == 3 \
            else frame.astype(float)
        # 2) Fondo local y contraste suavizado
        fondo = suaviza(I, G) / norma
        S = suaviza(np.abs(I - fondo), g)
        # 3) Maximos locales por encima del umbral
        M = maximum_filter(S, size=2 * w + 1, mode='nearest')
        r, c = np.nonzero((S == M) & (S > umbral))
        ok = (r >= w) & (r < alto - w) & (c >= w) & (c < ancho - w)
        r, c = r[ok], c[ok]
        # 4) Centroide de cada esfera (precision subpixel)
        x = np.empty(len(r))
        y = np.empty(len(r))
        for j in range(len(r)):
            P = S[r[j] - w:r[j] + w + 1, c[j] - w:c[j] + w + 1]
            P = np.maximum(P - P.max() / 2, 0)
            x[j] = c[j] + (dx * P).sum() / P.sum()
            y[j] = r[j] + (dy * P).sum() / P.sum()
        # 5) Enlace con el fotograma anterior
        ids = np.zeros(len(x), int)
        usado = np.zeros(len(xa), bool)
        for j in range(len(x)):
            if len(xa):
                d = np.hypot(xa - x[j], ya - y[j])
                m = d.argmin()
                if d[m] < Lmax and not usado[m]:
                    ids[j] = ida[m]
                    usado[m] = True
            if ids[j] == 0:
                nid += 1
                ids[j] = nid
        filas += [(x[j], y[j], f, ids[j]) for j in range(len(x))]
        xa, ya, ida = x, y, ids
    v.release()
    return np.array(filas, float).reshape(-1, 4)


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit('Uso: python seguimiento.py video.avi umbral w Lmax')
    fichero = sys.argv[1]
    umbral, w, Lmax = float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    tr = seguimiento(fichero, umbral, w, Lmax)
    salida = fichero.rsplit('.', 1)[0] + '_tr.csv'
    np.savetxt(salida, tr, delimiter=',', fmt=['%.3f', '%.3f', '%d', '%d'],
               header='x,y,fotograma,id', comments='')
    n = len(np.unique(tr[:, 3]))
    print(f'{len(tr)} detecciones, {n} trayectorias. Guardado en {salida}')
