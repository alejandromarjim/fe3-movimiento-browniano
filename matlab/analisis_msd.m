% analisis_msd.m  (Fisica Experimental III, practica 13)
% Desplazamiento cuadratico medio, deriva, D y kB a partir de la
% matriz tr = [x y fotograma id] que devuelve seguimiento.m.
% La matriz tr debe estar ya en el espacio de trabajo.

% Datos del experimento (sustituir por los propios)
esc = 0.150;     % um por pixel (Parte 1)
fps = 20;        % fotogramas por segundo
T   = 295.2;     % K
eta = 0.954e-3;  % Pa s, agua a esa temperatura
a   = 0.50e-6;   % m, radio de las esferas

nmax = round(fps);          % retardo maximo: 1 s
s2 = zeros(nmax,1);  N = zeros(nmax,1);
sx = 0;  sy = 0;  d1 = [];
for i = unique(tr(:,4))'
    q = tr(tr(:,4) == i, :);
    if size(q,1) < 10, continue, end  % cortas: fuera
    x = q(:,1)*esc;  y = q(:,2)*esc;
    if std(x) + std(y) < 0.1, continue, end  % inmoviles
    for n = 1:min(nmax, numel(x)-1)
        dx = x(1+n:end) - x(1:end-n);
        dy = y(1+n:end) - y(1:end-n);
        s2(n) = s2(n) + sum(dx.^2 + dy.^2);
        N(n)  = N(n) + numel(dx);
        if n == 1
            sx = sx + sum(dx);  sy = sy + sum(dy);
            d1 = [d1; dx];
        end
    end
end
tau = (1:nmax)'/fps;
msd = s2./N;                          % um^2

% Deriva: velocidad media de todas las esferas
vx = sx/N(1)*fps;  vy = sy/N(1)*fps;  % um/s
msd = msd - (vx^2 + vy^2)*tau.^2;

% Recta en los retardos cortos: msd = 4*D*tau + b
k = tau <= 0.5;
p = polyfit(tau(k), msd(k), 1);
D  = p(1)/4;                          % um^2/s
kB = 6*pi*eta*a*D*1e-12/T;
fprintf('D = %.3f um^2/s, b = %.4f um^2\n', D, p(2));
fprintf('v = (%.2f, %.2f) um/s\n', vx, vy);
fprintf('kB = %.3e J/K\n', kB);

figure;  plot(tau, msd, 'o', tau, polyval(p,tau), '-');
xlabel('\tau (s)');  ylabel('<\Delta r^2> (\mum^2)');

% Histograma de desplazamientos a un fotograma
figure;  histogram(d1, 'Normalization', 'pdf');  hold on
s = std(d1);  u = linspace(-5*s, 5*s, 200);
plot(u, exp(-u.^2/(2*s^2))/(s*sqrt(2*pi)));
xlabel('\Delta x (\mum)');
