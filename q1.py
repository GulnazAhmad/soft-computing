import numpy as np

# Relations
R1 = np.array([[0.3, 0.9, 0.6],
               [0.7, 0.2, 0.8],
               [0.5, 0.4, 0.1]])

R2 = np.array([[0.5, 0.4, 0.7],
               [0.2, 0.6, 0.8],
               [0.9, 0.3, 0.5]])

def max_min_composite(R1, R2):
    m, n = R1.shape[0], R2.shape[1]
    result = np.zeros((m, n))
    for i in range(m):
        for j in range(n):
            result[i, j] = max(min(R1[i, k], R2[k, j]) for k in range(R1.shape[1]))
    return result

def max_product_composite(R1, R2):
    m, n = R1.shape[0], R2.shape[1]
    result = np.zeros((m, n))
    for i in range(m):
        for j in range(n):
            result[i, j] = max(R1[i, k] * R2[k, j] for k in range(R1.shape[1]))
    return result

def max_average_composite(R1, R2):
    m, n = R1.shape[0], R2.shape[1]
    result = np.zeros((m, n))
    for i in range(m):
        for j in range(n):
            result[i, j] = max((R1[i, k] + R2[k, j]) / 2 for k in range(R1.shape[1]))
    return result

print("Max-Min Composite:\n", max_min_composite(R1, R2))
print("Max-Product Composite:\n", max_product_composite(R1, R2))
print("Max-Average Composite:\n", max_average_composite(R1, R2))
