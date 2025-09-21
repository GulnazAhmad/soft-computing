A = [0.2, 0.5, 0.7, 0.9, 1.0]
lambda_value = 0.2

def sugeno_measure(values, lam):
    g = values[0]
    for v in values[1:]:
        g = g + v + lam * g * v
    return g

print("Sugeno’s measure:", sugeno_measure(A, lambda_value))

