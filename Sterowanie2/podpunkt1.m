% Inicjalizacja i czyszczenie danych
close all; clear;

% Definicja parametrów układu
param_a1 = 9;
param_a2 = 7;
param_a3 = 8;

% Macierze dla przestrzeni stanu
state_matrix = [0, 1; 
               -param_a2 * param_a3, -(param_a2 + param_a3)];
input_matrix = [0; 1];
output_matrix = [-param_a1, 1];

% Przedział czasowy symulacji
time_vector = 0:0.01:5;

% Warunki początkowe stanu
initial_state = [0; 0];

% Stałe wejście systemu
step_input = 1;

% Funkcja opisująca dynamikę systemu
system_dynamics = @(time, state) state_matrix * state + input_matrix * step_input;

% Symulacja równań stanu z użyciem ODE45
[simulation_time, state_trajectory] = ode45(system_dynamics, time_vector, initial_state);

% Obliczenie odpowiedzi systemu na podstawie zmiennych stanu
system_output = (output_matrix * state_trajectory')';

% Wyznaczenie wartości ustalonej
steady_state_value = -param_a1 / (param_a2 * param_a3) * ones(size(simulation_time));

% Rysowanie wykresu odpowiedzi skokowej
figure;
hold on;
plot(simulation_time, system_output, 'b-', 'LineWidth', 1.5); % Odpowiedź systemu
plot(simulation_time, steady_state_value, 'g--', 'LineWidth', 1.5); % Wartość oczekiwana po ustaleniu
xlabel('Czas [s]');
ylabel('Wyjście systemu y(t)');
ylim([-1.25, 0.25]);
title({'Symulacja odpowiedzi skokowej', ...
       'z użyciem metody ode45'});
legend('Odpowiedź skokowa', 'Wartość ustalona', 'Location', 'SouthEast');
grid on;
hold off;
