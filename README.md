# Movimiento browniano y constante de Boltzmann

*[English below](#english)*

Seguimiento de microesferas en vídeos de microscopio, desplazamiento cuadrático medio y constante de Boltzmann. Se puede trabajar en **MATLAB** o en **Python**.

**Vídeo de ejemplo:** `datos/video_ejemplo.avi` es un vídeo **simulado** de 15 s (20 fotogramas por segundo, 0,15 µm por píxel) de esferas de 1 µm en agua a 22 °C, con D = 0,453 µm²/s. El análisis debe dar un valor cercano. Sirve para probar el código antes de la práctica; no sustituye a sus vídeos.

**Carpetas:** elija la de MATLAB o la de Python; las dos hacen lo mismo.
- `matlab/`: los programas de MATLAB.
- `python/`: los mismos programas en Python, como archivos `.py` y como cuadernos de Jupyter `.ipynb`, y `requirements.txt` con las librerías.
- `datos/`: datos de ejemplo para probar el código antes de la práctica.

**Descargar:** botón verde «Code» → «Download ZIP» y descomprima la carpeta.

## Opción 1: MATLAB (carpeta `matlab/`)

| Archivo | Para qué |
|---|---|
| `matlab/trayectorias_prueba.m` | Genera trayectorias inventadas con un coeficiente de difusión conocido, para comprobar el análisis (Parte 5). |
| `matlab/seguimiento.m` | Función que convierte un vídeo en la tabla de trayectorias `tr`: `tr = seguimiento('video1.avi', umbral, w, Lmax);` (Parte 6). |
| `matlab/ver_deteccion.m` | Dibuja las esferas detectadas sobre un fotograma y todas las trayectorias. Sirve para elegir `umbral`, `w` y `Lmax`. |
| `matlab/analisis_msd.m` | A partir de `tr`: desplazamiento cuadrático medio, deriva, D y k_B, e histograma de desplazamientos. |

**Orden de uso:** `trayectorias_prueba` → `analisis_msd` (comprobación); después, con cada vídeo, `seguimiento` → `ver_deteccion` → `analisis_msd`. Para probarlo con el vídeo de ejemplo, desde la carpeta `matlab`: `tr = seguimiento('../datos/video_ejemplo.avi', 15, 7, 6);`

**Necesita:** MATLAB R2019b o posterior, sin toolboxes. El seguimiento de un vídeo de 60 s tarda unos minutos.

## Opción 2: Python (carpeta `python/`, sin MATLAB)

| Archivo | Para qué |
|---|---|
| `python/movimiento_browniano.ipynb` | Cuaderno con todo el proceso en orden: comprobación con trayectorias inventadas, seguimiento del vídeo, comprobación de la detección y análisis (D, k_B y N_A). Viene preparado con el vídeo de ejemplo. |
| `python/seguimiento.py` | La función de seguimiento. Desde la terminal: `python seguimiento.py ../datos/video_ejemplo.avi 15 7 6` (guarda la tabla en `../datos/video_ejemplo_tr.csv`). |
| `python/ver_deteccion.py` | `python ver_deteccion.py ../datos/video_ejemplo.avi ../datos/video_ejemplo_tr.csv` |
| `python/analisis_msd.py` | `python analisis_msd.py ../datos/video_ejemplo_tr.csv` (cambie antes los datos del experimento del principio). |
| `python/trayectorias_prueba.py` | Genera `prueba_tr.csv`; después, `python analisis_msd.py prueba_tr.csv`. |

**Librerías** (`python/requirements.txt`): numpy, scipy, matplotlib, opencv-python y jupyter.

**Instalación (una vez):**
1. Instale Python 3.9 o posterior. Lo más sencillo es [Anaconda](https://www.anaconda.com/download), que ya trae casi todo; también vale Python de [python.org](https://www.python.org/downloads/).
2. Abra una terminal (en Windows, *Anaconda Prompt*), entre en la carpeta `python/` del repositorio e instale las librerías:
   ```
   pip install -r requirements.txt
   ```

**Uso:** los archivos `.py` se ejecutan con `python archivo.py` desde la carpeta `python/`. Los cuadernos `.ipynb` se abren con Jupyter (`jupyter notebook` o `jupyter lab` en la carpeta `python/`), con VS Code o subiéndolos a Google Colab; se ejecutan celda a celda (Mayús + Intro).

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
# English: Brownian Motion and Boltzmann's Constant

Tracking of microspheres in microscope videos, mean squared displacement and Boltzmann's constant. You can work in **MATLAB** or in **Python**.

**Sample video:** `datos/video_ejemplo.avi` is a **simulated** 15 s video (20 frames per second, 0.15 µm per pixel) of 1 µm spheres in water at 22 °C, with D = 0.453 µm²/s. The analysis should give a close value. It is for trying the code before the lab session; it does not replace your videos.

**Folders:** choose the MATLAB one or the Python one; both do the same.
- `matlab/`: the MATLAB programs.
- `python/`: the same programs in Python, as `.py` files and as Jupyter notebooks `.ipynb`, and `requirements.txt` with the libraries.
- `datos/`: sample data to try the code before the lab session.

**Download:** green “Code” button → “Download ZIP” and unzip the folder.

## Option 1: MATLAB (`matlab/` folder)

| File | Purpose |
|---|---|
| `matlab/trayectorias_prueba.m` | Generates invented trajectories with a known diffusion coefficient, to check the analysis (Part 5). |
| `matlab/seguimiento.m` | Function that turns a video into the trajectory table `tr`: `tr = seguimiento('video1.avi', umbral, w, Lmax);` (Part 6). |
| `matlab/ver_deteccion.m` | Plots the detected spheres on a frame and all the trajectories. Useful to choose `umbral`, `w` and `Lmax`. |
| `matlab/analisis_msd.m` | From `tr`: mean squared displacement, drift, D and k_B, and histogram of displacements. |

**Order of use:** `trayectorias_prueba` → `analisis_msd` (check); then, with each video, `seguimiento` → `ver_deteccion` → `analisis_msd`. To try it with the sample video, from the `matlab` folder: `tr = seguimiento('../datos/video_ejemplo.avi', 15, 7, 6);`

**Requires:** MATLAB R2019b or later, no toolboxes. Tracking a 60 s video takes a few minutes. Variable names and comments are in Spanish; the lab script explains them.

## Option 2: Python (`python/` folder, without MATLAB)

| File | Purpose |
|---|---|
| `python/movimiento_browniano.ipynb` | Notebook with the whole process in order: check with invented trajectories, tracking of the video, check of the detection and analysis (D, k_B and N_A). It comes ready with the sample video. Text in Spanish. |
| `python/seguimiento.py` | The tracking function. From the terminal: `python seguimiento.py ../datos/video_ejemplo.avi 15 7 6` (saves the table in `../datos/video_ejemplo_tr.csv`). |
| `python/ver_deteccion.py` | `python ver_deteccion.py ../datos/video_ejemplo.avi ../datos/video_ejemplo_tr.csv` |
| `python/analisis_msd.py` | `python analisis_msd.py ../datos/video_ejemplo_tr.csv` (first change the experiment data at the top). |
| `python/trayectorias_prueba.py` | Generates `prueba_tr.csv`; then `python analisis_msd.py prueba_tr.csv`. |

**Libraries** (`python/requirements.txt`): numpy, scipy, matplotlib, opencv-python and jupyter.

**Installation (once):**
1. Install Python 3.9 or later. The easiest option is [Anaconda](https://www.anaconda.com/download), which already includes almost everything; Python from [python.org](https://www.python.org/downloads/) also works.
2. Open a terminal (on Windows, *Anaconda Prompt*), go into the `python/` folder of the repository and install the libraries:
   ```
   pip install -r requirements.txt
   ```

**Usage:** the `.py` files run with `python file.py` from the `python/` folder. The `.ipynb` notebooks open with Jupyter (`jupyter notebook` or `jupyter lab` in the `python/` folder), with VS Code or by uploading them to Google Colab; run them cell by cell (Shift + Enter).

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
