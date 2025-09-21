import numpy as np
def R1(x, y):
    return np.exp(-((x - y) ** 2) / (2 * (1.5 ** 2)))

def R2(y, z):
    return np.exp(-((y - z) ** 2) / (2 * (2 ** 2)))

X = np.linspace(0, 10, 11)
Y = np.linspace(0, 10, 11)
Z = np.linspace(0, 10, 11)

# Max-Min Composition R1 o R2
R_comp = np.zeros((len(X), len(Z)))
for i, x in enumerate(X):
    for k, z in enumerate(Z):
        vals = [min(R1(x, y), R2(y, z)) for y in Y]
        R_comp[i, k] = max(vals)

print("Max-Min Composition R1 o R2:\n", R_comp)
