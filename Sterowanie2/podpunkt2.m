%Podpunkt 2

close all;
clear all;

% Parametry systemu
a3 = 8; % Definicja a3
a2 = 7; % Definicja a2
a1 = 9; % Definicja a1

% Macierze przestrzeni stanów
A = [0, 1; 
     -a2*a3, -(a3 + a2)];
B = [0; 1];
C = [-a1, 1];

% Wejście żądane
y_desired = 1; % Wartość żądana wyjścia
Kp = 1; % Współczynnik proporcjonalny LOSOWY?

% Wejście systemu w zamkniętej pętli
state_eq = @(t, x, u) A*x + B*u; % Funkcja stanu z u(t)

% Czas symulacji
tspan = 0:0.01:10; % Przedział czasowy

% Warunki początkowe
x0 = [0; 0]; % Poczatkowy stan systemu

% Funkcja do symulacji pętli regulacji typu P
[t, x] = ode45(@(t, x) ...
    state_eq(t, x, Kp * (y_desired - C*x)), tspan, x0);

% Oblicz wyjście y(t)
y = (C * x')';

% Oczekiwana wartość ustalona (teoretyczna)
y_end = ones(size(t)) * y_desired;

% Rysowanie wykresów
figure; hold on;
plot(t, y, 'b-', 'LineWidth', 1.5); % Odpowiedź układu zamkniętego
plot(t, y_end, 'g--', 'LineWidth', 1.5); % Wartość żądana
xlabel('Czas [s]');
ylabel('Wyjście y(t)');
title({'Odpowiedź układu regulacji typu P', 'Uzyskana dzięki funkcji ode45()'});
legend({'Odpowiedź układu', 'Wartość żądana'}, 'Location', 'SouthEast');
grid on;
hold off;

% Dodatkowy wykres zmiany stanów x1 i x2 w czasie
figure; hold on;
plot(t, x(:, 1), 'b-', 'LineWidth', 1.5); % Stan x1
plot(t, x(:, 2), 'g', 'LineWidth', 1.5); % Stan x2
xlabel('Czas [s]');
ylabel('Stany x_1 i x_2');
title('Zmiana stanów x_1 i x_2 w czasie');
legend({'x_1(t)', 'x_2(t)'}, 'Location', 'SouthEast');
grid on;
hold off;