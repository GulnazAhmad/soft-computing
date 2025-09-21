import numpy as np

# Define universe of discourse
X = np.linspace(0, 6, 7)   # x = 0,1,2,3,4,5,6
A = np.exp(-((X - 3) ** 2) / 2)  # Gaussian-like membership function

p = 0.3  # Yager's parameter

def yager_measure(values, p):
    g = values[0]
    for v in values[1:]:
        g = min(1, (g**p + v**p) ** (1/p))
    return g

result = yager_measure(A, p)

print("x values:", X)
print("Membership values A:", A)
print("Yager’s measure (p=0.3):", result)
