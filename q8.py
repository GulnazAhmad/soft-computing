membership_values = [0.0, 0.25, 0.5, 0.75, 1.0]
lambda_value = 0.5

def sugeno_measure(values, lam):
    g = values[0]
    for v in values[1:]:
        g = g + v + lam * g * v
    return g

print("Sugeno’s measure:", sugeno_measure(membership_values, lambda_value))

