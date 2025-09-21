import numpy as np

def triangular(x, a, b, c):
    if x <= a or x >= c:
        return 0
    elif x == b:
        return 1
    elif a < x < b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)

# Discretize domain
X = np.linspace(0, 10, 11)
A = np.array([triangular(x, 2, 5, 8) for x in X])

def R(x, y):
    return np.exp(-((x - y) ** 2) / (2 * (1.5 ** 2)))

# Max-Min Composition A o R
Y = np.linspace(0, 10, 11)
result = []
for y in Y:
    values = [min(A[i], R(X[i], y)) for i in range(len(X))]
    result.append(max(values))

print("Max-Min Composition A o R:\n", result)
