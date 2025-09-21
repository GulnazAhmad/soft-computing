import numpy as np

# Define fuzzy sets
X = ["a", "b", "c", "d"]
Y = [1, 2, 3, 4]

A = [0, 0.8, 0.6, 1]              # Membership of A
B = [0.2, 1, 0.8, 0]              # Membership of B

# Build fuzzy relation R
R = np.zeros((len(X), len(Y)))

for i, a in enumerate(A):
    for j, b in enumerate(B):
        R[i, j] = min(a, b)

print("Fuzzy Relation R (X -> Y):\n", R)
