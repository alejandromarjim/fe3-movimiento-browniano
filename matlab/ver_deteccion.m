% ver_deteccion.m  (Fisica Experimental III, practica 13)
% Dibuja sobre un fotograma las posiciones detectadas y, en otra
% figura, todas las trayectorias. Sirve para elegir umbral, w y Lmax.
fichero = 'video1.avi';   % el mismo que se paso a seguimiento
f = 1;                    % fotograma que se quiere ver

v = VideoReader(fichero);
I = mean(double(read(v, f)), 3);
q = tr(tr(:,3) == f, :);
figure;  imagesc(I);  colormap gray;  axis image;  hold on
plot(q(:,1), q(:,2), 'ro', 'MarkerSize', 12);
title(sprintf('Fotograma %d: %d esferas', f, size(q,1)));

figure;  hold on;  axis ij;  axis equal
for i = unique(tr(:,4))'
    q = tr(tr(:,4) == i, :);
    if size(q,1) >= 10
        plot(q(:,1), q(:,2), '-');
    end
end
xlabel('x (pixeles)');  ylabel('y (pixeles)');
