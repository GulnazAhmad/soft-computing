A = [0.2, 0.7, 1.0, 0.4]
B = [0.5, 0.6, 0.8, 0.9]

def Smax(a, b): return max(a, b)
def Sas(a, b): return a + b - a*b
def Sbs(a, b): return min(1, a + b)
def Sds(a, b):
    if b == 0: return a
    elif a == 0: return b
    else: return 1

Smax_set = [Smax(a, b) for a, b in zip(A, B)]
Sas_set = [Sas(a, b) for a, b in zip(A, B)]
Sbs_set = [Sbs(a, b) for a, b in zip(A, B)]
Sds_set = [Sds(a, b) for a, b in zip(A, B)]

print("Maximum T-conorm:", Smax_set)
print("Algebraic Sum T-conorm:", Sas_set)
print("Bounded Sum T-conorm:", Sbs_set)
print("Drastic Sum T-conorm:", Sds_set)
