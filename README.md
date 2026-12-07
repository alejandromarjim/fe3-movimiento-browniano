# Movimiento browniano y constante de Boltzmann

*[English below](#english)*

Seguimiento de microesferas en vídeos de microscopio, desplazamiento cuadrático medio y constante de Boltzmann.

| Archivo | Para qué |
|---|---|
| `trayectorias_prueba.m` | Genera trayectorias inventadas con un coeficiente de difusión conocido, para comprobar el análisis (Parte 5). |
| `seguimiento.m` | Función que convierte un vídeo en la tabla de trayectorias `tr`: `tr = seguimiento('video1.avi', umbral, w, Lmax);` (Parte 6). |
| `ver_deteccion.m` | Dibuja las esferas detectadas sobre un fotograma y todas las trayectorias. Sirve para elegir `umbral`, `w` y `Lmax`. |
| `analisis_msd.m` | A partir de `tr`: desplazamiento cuadrático medio, deriva, D y k_B, e histograma de desplazamientos. |

**Orden de uso:** `trayectorias_prueba` → `analisis_msd` (comprobación); después, con cada vídeo, `seguimiento` → `ver_deteccion` → `analisis_msd`.

**Programas necesarios**
- MATLAB R2019b o posterior. No necesita toolboxes.
- El programa de captura de la cámara del microscopio, que grabe en AVI o MP4.

El seguimiento de un vídeo de 60 s tarda unos minutos.

**Descargar:** botón verde «Code» → «Download ZIP». Descomprima la carpeta y ábrala en MATLAB como carpeta de trabajo.

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
## English: Brownian Motion and Boltzmann's Constant

Tracking of microspheres in microscope videos, mean squared displacement and Boltzmann's constant.

| File | Purpose |
|---|---|
| `trayectorias_prueba.m` | Generates invented trajectories with a known diffusion coefficient, to check the analysis (Part 5). |
| `seguimiento.m` | Function that turns a video into the trajectory table `tr`: `tr = seguimiento('video1.avi', umbral, w, Lmax);` (Part 6). |
| `ver_deteccion.m` | Plots the detected spheres on top of a frame and all the trajectories. Useful to choose `umbral`, `w` and `Lmax`. |
| `analisis_msd.m` | From `tr`: mean squared displacement, drift, D and k_B, and histogram of displacements. |

**Order of use:** `trayectorias_prueba` → `analisis_msd` (check); then, with each video, `seguimiento` → `ver_deteccion` → `analisis_msd`.

**Required software**
- MATLAB R2019b or later. No toolboxes needed.
- The capture software of the microscope camera, recording in AVI or MP4.

The variable names and comments of the code are in Spanish; the lab script explains them. Tracking a 60 s video takes a few minutes.

**Download:** green “Code” button → “Download ZIP”. Unzip the folder and open it in MATLAB as the working folder.

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
