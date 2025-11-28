import numpy as np
import matplotlib.pyplot as plt

# ETAP 1 #

# Prawdziwe wartości parametrów obiektu (theta_p)
theta_p = [1, 1, 1]
# Tworzymy tablice na dane wejściowe (u) oraz wyjściowe (y)
inputs = np.zeros(200)  # Wejścia
outputs = np.zeros(200)  # Wyjścia

# Generowanie danych wejściowych i wyjściowych
for k in range(2, 200):
    # Zakłócenia - liczby losowe w przedziale [-0.1, 0.1]
    noise = np.random.rand() * 0.1 * 2 - 0.1

    # Wejście obiektu - liczby losowe w przedziale [-5, 5]
    inputs[k] = np.random.rand() * 5 * 2 - 5

    # Wyjście obiektu
    outputs[k] = (theta_p[0] * inputs[k] +
                  theta_p[1] * inputs[k - 1] +
                  theta_p[2] * inputs[k - 2] + noise)

# ETAP 2 #

# Inicjalizacja estymatora obiektu (theta_e)
theta_est = np.zeros((200, 3, 1))  # Tablica na 200 estymatorów 3x1

# Inicjalizacja macierzy wagowej P
P = np.zeros((200, 3, 3))  # Tablica na 200 macierzy 3x3
P[0] = np.array([[100, 0, 0],
                 [0, 100, 0],
                 [0, 0, 100]])
P[1] = P[0]

# Algorytm estymacji (RLS)
for k in range(2, 200):
    # Phi (czyt. fi) - wektor wejściowy jako macierz 3x1
    phi = np.array([[inputs[k]], [inputs[k - 1]], [inputs[k - 2]]])

    # Aktualizacja macierzy wagowej P
    P[k] = P[k - 1] - ((P[k - 1] @ phi @ phi.T @ P[k - 1]) / (1 + phi.T @ P[k - 1] @ phi))

    # Estymator theta_e
    theta_est[k] = theta_est[k - 1] + (P[k] @ phi * (outputs[k] - phi.T @ theta_est[k - 1]))

# Wizualizacja zmian estymatora
theta_est_values = theta_est.reshape(200, 3)
plt.figure(figsize=(12, 8))

# Dodanie linii poziomej dla prawdziwych wartości theta
plt.axhline(1, color='red', linestyle=':', linewidth=2, label=r'Prawdziwe $\Theta_p$')
# Zmienione style i kolory dla wykresów
plt.plot(range(200), theta_est_values[:, 0], label=r'$\Theta_{e1}$', color='royalblue', linestyle='--', markersize=7)
plt.plot(range(200), theta_est_values[:, 1], label=r'$\Theta_{e2}$', color='darkorange', linestyle='--', markersize=7)
plt.plot(range(200), theta_est_values[:, 2], label=r'$\Theta_{e3}$', color='green', linestyle='--', markersize=7)



# Tytuł i etykiety osi
plt.title(r'Zmiana estymaty $\Theta_e$ w odpowiedzi na dane wejściowe, przy stałym $\Theta_p$', fontsize=16, weight='bold')
plt.xlabel('Kroki estymacji', fontsize=14)
plt.ylabel(r'Wartość $\Theta$', fontsize=14)

# Ulepszona legenda
plt.legend(fontsize=12, loc='lower right', frameon=True, edgecolor='black', shadow=True)

# Ulepszona siatka
plt.grid(True, which='both', linestyle='--', color='gray', alpha=0.5)

# Większe marginesy i dostosowanie wykresu
plt.tight_layout()

# Wyświetlanie wykresu
plt.show()

#####################################
# ETAP 3 #

# Zmienność drugiego parametru theta_p (theta_p[1] zmienia się w czasie)
theta_p = [1, 1, 1]  # Wartości prawdziwe theta

# Inicjalizacja tablic na dane wejściowe i wyjściowe
inputs = np.zeros(200)
outputs = np.zeros(200)

# Generowanie danych z czasową zmiennością drugiego parametru
for k in range(2, 200):
    # Drugi parametr theta_p zmienny w czasie (sinusoidalna zmiana)
    theta_p[1] = (0.1 * np.sin(0.1 * k)) + 1

    # Zakłócenia
    noise = np.random.rand() * 0.1 * 2 - 0.1

    # Wejście obiektu
    inputs[k] = np.random.rand() * 5 * 2 - 5

    # Wyjście obiektu
    outputs[k] = (theta_p[0] * inputs[k] +
                  theta_p[1] * inputs[k - 1] +
                  theta_p[2] * inputs[k - 2] + noise)

# Inicjalizacja estymatora
theta_est = np.zeros((200, 3, 1))
P = np.zeros((200, 3, 3))
P[0] = np.array([[100, 0, 0],
                 [0, 100, 0],
                 [0, 0, 100]])
P[1] = P[0]

# Element zapominania (lambda)
lambda_factor = 0.95

# Estymacja z zapominaniem
for k in range(2, 200):
    phi = np.array([[inputs[k]], [inputs[k - 1]], [inputs[k - 2]]])

    # Aktualizacja macierzy wagowej P z elementem zapominania
    P[k] = (1 / lambda_factor) * (P[k - 1] - ((P[k - 1] @ phi @ phi.T @ P[k - 1]) /
                                               (lambda_factor + phi.T @ P[k - 1] @ phi)))

    # Estymator theta_e
    theta_est[k] = theta_est[k - 1] + (P[k] @ phi * (outputs[k] - phi.T @ theta_est[k - 1]))

# Wizualizacja wyników
theta_est_values = theta_est.reshape(200, 3)  # Przekształcenie do tablicy 2D
theta_p_values = [(1, (0.1 * np.sin(0.1 * k)) + 1, 1) for k in range(200)]  # Prawdziwe wartości theta_p
theta_p_values = np.array(theta_p_values)

# Wykres zmian estymatora i rzeczywistych wartości
plt.figure(figsize=(12, 8))
# Wartość theta_p2 w czasie
plt.plot(range(200), theta_p_values[:, 1], label=r'Prawdziwe $\Theta_{p2}$ ', linestyle='--', color='purple', markersize=7)

# Dodatkowa linia pozioma
plt.axhline(1, color='black', linestyle=':', linewidth=2, label=r'Prawdziwe $\Theta_{p1}$ i $\Theta_{p3}$')
# Zmienione style i kolory dla wykresów
plt.plot(range(200), theta_est_values[:, 0], label=r'Estymator $\Theta_{e1}$', color='royalblue', linestyle='-', markersize=4)
plt.plot(range(200), theta_est_values[:, 1], label=r'Estymator $\Theta_{e2}$', color='red', linestyle='--', markersize=7)
plt.plot(range(200), theta_est_values[:, 2], label=r'Estymator $\Theta_{e3}$', color='green', linestyle='-.', markersize=4)



# Tytuł i etykiety osi
plt.title(r'Zmiana estymatora ($\Theta_e$) oraz jego rzeczywistej wartości ($\Theta_p$) w czasie dla $\lambda$ =0,95', fontsize=16, weight='bold')
plt.xlabel('Kroki estymacji', fontsize=14)
plt.ylabel(r'Wartość $\Theta$', fontsize=14)

# Ulepszona legenda
plt.legend(fontsize=12, loc='lower right', frameon=True, edgecolor='black', shadow=True)

# Ulepszona siatka
plt.grid(True, which='both', linestyle='--', color='gray', alpha=0.5)

# Większe marginesy i dostosowanie wykresu
plt.tight_layout()

# Wyświetlanie wykresu
plt.show()


#####################################
#####################################
# ETAP 4 #
# Zmieniamy żądanie 'd' na losowe w każdym kroku
# Zmieniamy sposób generowania 'd', aby było losowe w przedziale np. [0, 10]

# inicjalizujemy tablice dla wejść
u = np.zeros(200)
y = np.zeros(200) # wyjścia

# przepisujemy "aktualne" ("najświeższe") theta estymowane
# i macierz wagową do indeksu 2)
# ponieważ nową pętle będziemy indeksować od 2
theta_est[2] = theta_est[199]
P[2] = P[199]

for k in range(2, 200):
    # Zmienność żądania - generowanie losowego d w każdym kroku
    d = np.random.uniform(0, 10)  # Losowa wartość w przedziale [0, 10]

    # sygnał wejściowy
    u[k] = (d - theta_est[k][1, 0] * u[k-1] - theta_est[k][2, 0] * u[k-2]) / theta_est[k][0, 0]

    # drugi parametr obiektu zmienny w czasie
    # sinus w zakresie od 0.9 do 1.1 z powolnymi zmianami
    theta_p[1] = (0.1 * np.sin(0.1*k)) + 1

    # zakłócenia - liczby losowe z przedziału -0.1 do 0.1
    z = np.random.rand() * 0.1 * 2 - 0.1

    # wyjście obiektu
    y[k] = theta_p[0] * u[k] + theta_p[1] * u[k - 1] + theta_p[2] * u[k - 2] + z

    # phi (czyt. fi) jako macierz 3x1 - macierz wejść
    phi = np.array([[u[k]], [u[k - 1]], [u[k - 2]]])

    # liczymy macierz wagową 'p' dla chwili 'k'
    P[k] = (1 / lambda_factor) * (P[k-1] - ((P[k-1] @ phi @ phi.T @ P[k-1]) / (lambda_factor + phi.T @ P[k-1] @ phi)))

    # liczymy estymator w chwili 'k'
    theta_est[k] = theta_est[k-1] + (P[k] @ phi * (y[k] - phi.T @ theta_est[k-1]))

# Wizualizacja wyników
plt.figure(figsize=(12, 8))


# Wykres wejścia sterującego (u[k])
plt.plot(range(200), u, label='Wejście sterujące (u[k])', marker='o', color='orange', linestyle=' ', markersize=4)

# Wykres wyjścia systemu (y[k])
plt.plot(range(200), y, label='Wyjście systemu (y[k])',linestyle='--', color='blue')


# Wykres żądania (d)
plt.plot(range(200), [np.random.uniform(0, 10) for _ in range(200)], label='Wartość zadana (d)', linestyle='--', color='red')

# Tytuł i osie
plt.title('Porównanie wartości zadanej, wejścia sterującego i wyjścia systemu', fontsize=14)
plt.xlabel('Pomiar', fontsize=12)
plt.ylabel('Wartość', fontsize=12)
plt.legend(fontsize=10)
plt.grid(True)
plt.show()




