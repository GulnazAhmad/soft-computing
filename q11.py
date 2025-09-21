import numpy as np

membership_values = [0.0, 0.25, 0.5, 0.75, 1.0]
p = 2

def yager_measure(values, p):
    g = values[0]
    for v in values[1:]:
        g = min(1, (g**p + v**p) ** (1/p))
    return g

print("Yager’s measure:", yager_measure(membership_values, p))
