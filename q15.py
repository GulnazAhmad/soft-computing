mary = 0.8
ram = 0.65

not_mary = 1 - mary
mary_and_ram = min(mary, ram)
mary_or_ram = max(mary, ram)
implication = max(1 - mary, ram)

print("Mary is not efficient:", not_mary)
print("Mary AND Ram efficient:", mary_and_ram)
print("Mary OR Ram efficient:", mary_or_ram)
print("If Mary efficient THEN Ram efficient:", implication)
