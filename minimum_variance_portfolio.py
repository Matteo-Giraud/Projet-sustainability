import cvxpy as cp
import numpy as np
import pandas as pd


def make_positive_semidefinite(matrix, epsilon=1e-8):
    # symétriser
    matrix = (matrix + matrix.T) / 2

    # valeurs propres
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)

    # tronquer les valeurs propres négatives
    eigenvalues_clipped = np.clip(eigenvalues, epsilon, None)

    # reconstruire la matrice PSD
    matrix_psd = eigenvectors @ np.diag(eigenvalues_clipped) @ eigenvectors.T

    # resymétriser
    matrix_psd = (matrix_psd + matrix_psd.T) / 2

    return matrix_psd


def solve_minimum_variance_portfolio(sigma_hat):
    sigma = sigma_hat.to_numpy()

    # rendre la matrice PSD
    sigma_psd = make_positive_semidefinite(sigma)

    n = sigma_psd.shape[0]
    w = cp.Variable(n)

    objective = cp.Minimize(cp.quad_form(w, sigma_psd))

    constraints = [
        cp.sum(w) == 1,
        w >= 0
    ]

    problem = cp.Problem(objective, constraints)
    problem.solve(solver=cp.SCS, verbose=False)

    if w.value is None:
        raise ValueError("Optimization failed: no solution found.")

    weights = pd.Series(w.value, index=sigma_hat.index, name="weight")

    return weights