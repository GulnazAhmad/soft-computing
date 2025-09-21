A = [0.2, 0.5, 0.7, 0.9, 1.0]
p = 0.9

def yager_complement(values, p):
    return [(1 - v**p) ** (1/p) for v in values]

print("Yager’s complement:", yager_complement(A, p))
