import numpy as np

def editMatrix(X):
    X = np.asarray(X, dtype=float)
    n, m = X.shape

    B = np.zeros((n, m))

    for j in range(m):
        col = X[:, j]

        mean = np.mean(col)
        variance = np.var(col)

        target_mean = j + 1
        target_variance = target_mean ** 4

        if variance != 0:
            B[:, j] = (
                target_mean
                + (col - mean) * np.sqrt(target_variance / variance)
            )
        else:
            B[:, j] = target_mean

    return B
