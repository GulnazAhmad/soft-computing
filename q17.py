import numpy as np

# Define fuzzy sets
A = [0, 0.8, 0.6, 1]          # Membership of A
B = [0.2, 1, 0.8, 0]          # Membership of B
C = [0, 0.4, 1, 0.8]          # Membership of C

# Negation of A
A_neg = [1 - val for val in A]

# Build fuzzy relation using implication rule
B_prime = []
for i in range(len(B)):
    b_rule = max(min(A[j], B[i]) for j in range(len(A)))   # If x is A then y is B
    c_rule = max(min(A_neg[j], C[i]) for j in range(len(A))) # Else y is C
    B_prime.append(max(b_rule, c_rule))   # Final conclusion

print("Fuzzy conclusion B’:", B_prime)
