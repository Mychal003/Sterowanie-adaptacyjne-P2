close all;
clear all;

% System Parameters
a1 = 9;
a2 = 7;
a3 = 8;

% State-space matrices
A = [0, -a2*a3; 
     1, -(a3 + a2)];
B = [-a1; 1];
C = [0, 1];

% Observer pole placement
lambda1 = -1;
lambda2 = -2;
L = [a2 + a3 - lambda1 - lambda2; a2 * a3 - lambda1 * lambda2];

% Simulation parameters
u0 = 0;
u_end = 1;

x0_1 = 10; % Initial condition for x1 INNY W OBIEKTK-MODEL
x0_2 = 0;  % Initial condition for x2

t = 4; % Simulation time

% Run Simulink model
[out] = sim("s3.slx", t);

% Extract states
x1_true = out.oXreal(:, 1); % First state from real signal
x2_true = out.oXreal(:, 2); % Second state from real signal
x1_est = out.oXest(:, 1);   % First state from estimated signal
x2_est = out.oXest(:, 2);   % Second state from estimated signal

% Plot x1
figure(1); hold on;
grid on;
plot(out.tout, x1_true, 'b', 'LineWidth', 1.5); % Real x1
plot(out.tout, x1_est, 'r', 'LineWidth', 1.5); % Estimated x1
xlabel('Czas[s]');
ylabel('x_1');
legend({'Prawdziwe x_2', 'x_2 na obserwatorze'}, 'Location', 'Best');
title('Prawdziwe x_1 i x_1 na obserwatorze');
hold off;

% Plot x2
figure(2); hold on;
grid on;
plot(out.tout, x2_true, 'b', 'LineWidth', 1.5); % Real x2
plot(out.tout, x2_est, 'r', 'LineWidth', 1.5); % Estimated x2
xlabel('Czas[s]');
ylabel('x_2');
legend({'Prawdziwe x_2', 'x_2 na obserwatorze'}, 'Location', 'Best');
title('Prawdziwe x_2 i x_2 na obserwatorze');
hold off;
