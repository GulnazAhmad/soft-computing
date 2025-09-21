import numpy as np

X = np.linspace(0, 10, 11)
A = np.exp(-((X - 3) ** 2) / 2)
A_complement = 1 - A

print("x values:", X)
print("Membership values A:", A)
print("Complement of A:", A_complement)
