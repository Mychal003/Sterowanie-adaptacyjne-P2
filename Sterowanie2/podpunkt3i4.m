% Inicjalizacja i czyszczenie
close all;
clear;

% Definicja parametrów systemu
a1 = 9;
a2 = 7;
a3 = 8;

% Zdefiniowanie równań stanu systemu
A = [0, 1; 
     -a2 * a3, -(a2 + a3)];
B = [0; 1];
C = [-a1, 1];

% Wartość zadana dla wyjścia
desired_output = 1;

% Parametry regulatora LQR
Q = eye(2) * 0; % Brak karania stanów (zerowa macierz Q)
R = 1;          % Karanie sterowania (skalar)

% Obliczenie wzmocnienia LQR
lqr_gain = lqr(A, B, Q, R);

% Wyznaczenie punktów równowagi
equilibrium_state = [desired_output / a1; 0]; % Równowaga dla stanu
equilibrium_input = desired_output / (-C * (A \ B)); % Równowaga dla wejścia

% Funkcja opisująca zachowanie układu w przestrzeni stanów
state_dynamics = @(t, state) A * state + B * (equilibrium_input - lqr_gain * (state - equilibrium_state));

% Zakres czasu symulacji
time_range = 0:0.01:10;

% Warunki początkowe systemu
initial_state = [0; 0];

% Rozwiązywanie równań stanu za pomocą ODE45
[time, state_trajectory] = ode45(@(t, x) state_dynamics(t, x), time_range, initial_state);

% Wyjście układu
system_output = (C * state_trajectory')';

% Rysowanie wykresów dla wyjścia
figure;
hold on;
plot(time, system_output, 'b-', 'LineWidth', 1.5); % Wyjście systemu
plot(time, desired_output * ones(size(time)), 'g--', 'LineWidth', 1.5); % Oczekiwane wyjście
xlabel('Czas [s]');
ylabel('Wyjście y(t)');
title('Odpowiedź układu z regulatorem LQR');
legend('y(t)', 'Wartość zadana', 'Location', 'SouthEast');
grid on;
hold off;

% Rysowanie stanów systemu
figure;
hold on;
plot(time, state_trajectory(:, 1), 'b-', 'LineWidth', 1.5); % Stan x1
plot(time, state_trajectory(:, 2), 'g--', 'LineWidth', 1.5); % Stan x2
xlabel('Czas [s]');
ylabel('Stany x_1 i x_2');
title('Ewolucja stanów układu regulowanego LQR');
legend('x_1(t)', 'x_2(t)', 'Location', 'SouthEast');
grid on;
hold off;
