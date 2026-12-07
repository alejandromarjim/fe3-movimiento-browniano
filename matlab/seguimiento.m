function tr = seguimiento(fichero, umbral, w, Lmax)
% SEGUIMIENTO  Detecta y sigue esferas en un video de microscopia.
%   tr = seguimiento(fichero, umbral, w, Lmax)
% (Fisica Experimental III, practica 13. Necesita MATLAB R2019b o
% posterior por la propiedad NumFrames; no usa ninguna toolbox.)
% umbral: contraste minimo (niveles de gris)
% w: semianchura de la ventana (pixeles)
% Lmax: salto maximo entre fotogramas (pixeles)
% tr: [x y fotograma id], con x e y en pixeles

v = VideoReader(fichero);
nf = v.NumFrames;

% 1) Filtros gaussianos: g suaviza y G estima el fondo
u = -w:w;
g = exp(-u.^2/(2*(0.3*w)^2));  g = g/sum(g);
U = -4*w:4*w;
G = exp(-U.^2/(2*(2*w)^2));    G = G/sum(G);
norma = conv2(G, G, ones(v.Height, v.Width), 'same');
[dx, dy] = meshgrid(u, u);

tr = zeros(0,4);  xa = [];  ya = [];  ida = [];  nid = 0;
for f = 1:nf
    I = mean(double(read(v, f)), 3);
    % 2) Fondo local y contraste suavizado
    fondo = conv2(G, G, I, 'same')./norma;
    S = conv2(g, g, abs(I - fondo), 'same');
    % 3) Maximos locales por encima del umbral
    M = movmax(movmax(S, 2*w+1, 1), 2*w+1, 2);
    [r, c] = find(S == M & S > umbral);
    ok = r > w & r <= size(S,1)-w ...
       & c > w & c <= size(S,2)-w;
    r = r(ok);  c = c(ok);
    % 4) Centroide de cada esfera (precision subpixel)
    n = numel(r);  x = zeros(n,1);  y = zeros(n,1);
    for j = 1:n
        P = S(r(j)+u, c(j)+u);
        P = max(P - max(P(:))/2, 0);
        x(j) = c(j) + sum(dx(:).*P(:))/sum(P(:));
        y(j) = r(j) + sum(dy(:).*P(:))/sum(P(:));
    end
    % 5) Enlace con el fotograma anterior
    id = zeros(n,1);  usado = false(size(xa));
    for j = 1:n
        if ~isempty(xa)
            [d, m] = min(hypot(xa - x(j), ya - y(j)));
            if d < Lmax && ~usado(m)
                id(j) = ida(m);  usado(m) = true;
            end
        end
        if id(j) == 0
            nid = nid + 1;  id(j) = nid;
        end
    end
    tr = [tr; x, y, f*ones(n,1), id];
    xa = x;  ya = y;  ida = id;
end
end
