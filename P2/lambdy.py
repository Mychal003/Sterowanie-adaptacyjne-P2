import numpy as np
import matplotlib.pyplot as plt

# Defining the array of lambda values
lambdas = [round(0.1 * i, 2) for i in range(1, 10, 2)] + [0.99]
N = 200  # Number of iterations

# True parameters (theta_p), with theta_p[1] varying over time
theta_p = [1, 1, 1]

# Lists to store MSEs and dictionaries to store estimation results
mse_list = []
theta_e_dict = {}
y_dict = {}
u_dict = {}

# Loop over each lambda value
for lambdaa in lambdas:

    # Initialize input (u) and output (y) arrays
    u = np.zeros(N)
    y = np.zeros(N)

    # Initialize estimated parameters (theta_e) and covariance matrix (p)
    theta_e = np.zeros((N, 3, 1))  # For storing estimated parameters over time
    p = np.zeros((N, 3, 3))

    # Initialize p[0] and p[1] with large values to start
    p[0] = np.array([[100, 0, 0],
                     [0, 100, 0],
                     [0, 0, 100]])
    p[1] = p[0].copy()

    # Estimation Phase
    for k in range(2, N):
        # Update the time-varying true parameter theta_p[1]
        theta_p_1 = (0.1 * np.sin(0.1 * k)) + 1

        # Generate random input u[k] in the range [-10, 10]
        u[k] = np.random.rand() * 20 - 10

        # Generate noise z in the range [-0.1, 0.1]
        z = np.random.rand() * 0.2 - 0.1

        # Compute the output y[k] using the true parameters
        y[k] = theta_p[0] * u[k] + theta_p_1 * u[k - 1] + theta_p[2] * u[k - 2] + z

        # Construct phi vector
        phi = np.array([[u[k]],
                        [u[k - 1]],
                        [u[k - 2]]])

        # Update the covariance matrix p[k]
        p[k] = (1 / lambdaa) * (p[k - 1] - (p[k - 1] @ phi @ phi.T @ p[k - 1]) / (lambdaa + phi.T @ p[k - 1] @ phi))

        # Update the estimated parameters theta_e[k]
        theta_e[k] = theta_e[k - 1] + p[k] @ phi * (y[k] - phi.T @ theta_e[k - 1])

   # Compute MSE between estimated and true time-varying parameter over the iterations
    theta_e_values = theta_e.reshape(N, 3)
    theta_p_values = np.zeros((N, 3))
    theta_p_values[:, 0] = 1
    theta_p_values[:, 2] = 1
    theta_p_values[:, 1] = [(0.1 * np.sin(0.1 * k)) + 1 for k in range(N)]

    # Calculate MSE between estimated and true time-varying parameter theta_p[1]
    errors = theta_e_values[:, 1] - theta_p_values[:, 1]
    mse = np.mean(np.square(errors))
    mse_list.append(mse)

    # Store results for this lambda
    theta_e_dict[lambdaa] = theta_e.copy()
    y_dict[lambdaa] = y.copy()
    u_dict[lambdaa] = u.copy()


# Plotting estimated parameters over time for each lambda
for lambdaa in lambdas:
    theta_e = theta_e_dict[lambdaa]
    theta_e_values = theta_e.reshape(N, 3)

    plt.figure(figsize=(12, 6))

    # Plotting the true parameter theta_p[1]
    plt.plot(range(N), theta_p_values[:, 1], label=r'Prawdziwe $\Theta_{p2}$', linestyle='--', color='black')

    plt.axhline(1, color='red', linestyle='--', label=r'Prawdziwe $\Theta_{p1}$ i $\Theta_{p3}$')

    plt.plot(range(N), theta_e_values[:, 0], label=r'$\Theta_{e1}$')
    plt.plot(range(N), theta_e_values[:, 1], label=r'$\Theta_{e2}$')
    plt.plot(range(N), theta_e_values[:, 2], label=r'$\Theta_{e3}$')

    # Generating true theta_p values over time
    theta_p_values = np.zeros((N, 3))
    theta_p_values[:, 0] = 1
    theta_p_values[:, 2] = 1
    theta_p_values[:, 1] = [(0.1 * np.sin(0.1 * k)) + 1 for k in range(N)]

    plt.title(f'Estymaty $\Theta_e$ w czasie dla $\lambda$ = {lambdaa}', fontsize=15)
    plt.xlabel('Krok estymacji', fontsize=13)
    plt.ylabel(r'Wartość', fontsize=13)
    plt.legend(fontsize=11)
    plt.xlim([0, N])
    plt.grid(True)
    plt.show()

# Combined plot for all lambdas (MSE vs lambda)
plt.figure(figsize=(10, 6))
plt.plot(lambdas, mse_list, marker='o')
plt.title('Zależność błędu średniokwadratowego (estymowanego $\\theta_{e2}$, prawdziwego $\\theta_{p2}$) w zależności od $\\lambda$', fontsize=14)
plt.xlabel(r'$\lambda$', fontsize=13)
plt.ylabel('MSE', fontsize=13)
plt.grid(True)
plt.show()

