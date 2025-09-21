A = [0.2, 0.7, 1.0, 0.4, 1.0, 0.0]
B = [0.5, 0.6, 0.8, 0.9, 1.0, 0.0]

def Tmin(a, b): return min(a, b)
def Tap(a, b): return a * b
def Tbp(a, b): return max(0, a + b - 1)
def Tdp(a, b):
    if b == 1: return a
    elif a == 1: return b
    else: return 0

Tmin_set = [Tmin(a, b) for a, b in zip(A, B)]
Tap_set = [Tap(a, b) for a, b in zip(A, B)]
Tbp_set = [Tbp(a, b) for a, b in zip(A, B)]
Tdp_set = [Tdp(a, b) for a, b in zip(A, B)]

print("Minimum T-norm:", Tmin_set)
print("Algebraic Product T-norm:", Tap_set)
print("Bounded Product T-norm:", Tbp_set)
print("Drastic Product T-norm:", Tdp_set)
