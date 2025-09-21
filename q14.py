import numpy as np
sigma = 2
X = np.linspace(-6, 6, 13)
A = np.exp(-(X**2) / (2 * sigma**2))

lambda_value = 0.7
p = 7

# Complements
A_complement = 1 - A
A_sugeno = (1 - A) / (1 + lambda_value * A)
A_yager = (1 - A**p) ** (1/p)

print("x values:", X)
print("Membership values A:", A)
print("Standard complement:", A_complement)
print("Sugeno’s complement:", A_sugeno)
print("Yager’s complement:", A_yager)
