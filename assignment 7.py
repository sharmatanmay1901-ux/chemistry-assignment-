# A = epsilon * c * l, therefore c = A / (epsilon * l)
print("BEER-LAMBERT LAW CALCULATOR")

A = float(input("Enter absorbance (A): "))
epsilon = float(input("Enter molar absorptivity (epsilon): "))
path_length = float(input("Enter path length (cm): "))

if A < 0 or epsilon <= 0 or path_length <= 0:
    print("Invalid input. Absorbance must be non-negative; epsilon and path length must be positive.")
else:
    concentration = A / (epsilon * path_length)
    print(f"Concentration = {concentration:.6g} mol/L")