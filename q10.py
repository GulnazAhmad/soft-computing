import numpy as np
X = np.linspace(0, 6, 7)
A = np.exp(-((X - 3) ** 2) / 2)
lambda_value = 0.3
def sugeno_measure(values, lam):
    g = values[0]
    for v in values[1:]:
        g = g + v + lam * g * v
    return g
print("x values:", X)
print("Membership values A:", A)
print("Sugeno’s measure:", sugeno_measure(A, lambda_value))
