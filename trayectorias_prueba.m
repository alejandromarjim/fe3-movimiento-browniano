% trayectorias_prueba.m  (Fisica Experimental III, practica 13)
% Genera paseos aleatorios con D conocido para comprobar analisis_msd.m.
% Despues de ejecutarlo, ejecute analisis_msd: debe recuperar D0.

% Trayectorias sinteticas con D conocido
D0 = 0.45;  fps = 20;  esc = 0.150;  % um^2/s, 1/s, um/px
np = 50;  nf = 1000;  sig = 0.03;    % sig: error (um)
paso = sqrt(2*D0/fps);               % paso por eje (um)
tr = zeros(0,4);
for i = 1:np
    x = cumsum(paso*randn(nf,1)) + sig*randn(nf,1);
    y = cumsum(paso*randn(nf,1)) + sig*randn(nf,1);
    tr = [tr; x/esc, y/esc, (1:nf)', i*ones(nf,1)];
end
