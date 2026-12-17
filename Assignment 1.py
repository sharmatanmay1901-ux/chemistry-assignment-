#!print("WATER HARDNESS CALCULATOR")

V = float(input("Enter volume of EDTA consumed (mL): "))
M = float(input("Enter molarity of EDTA (mol/L): "))
S = float(input("Enter volume of water sample (mL): "))

if V < 0 or M < 0 or S <= 0:
    print("Invalid input. Volumes and molarity must be non-negative, and sample volume must be positive.")
else:
    hardness = (V * M * 100000) / S
    print(f"Total hardness = {hardness:.2f} mg/L as CaCO3")

    if hardness < 60:
        category = "Soft water"
    elif hardness <= 120:
        category = "Moderately hard water"
    elif hardness <= 180:
        category = "Hard water"
    else:
        category = "Very hard water"
    print("Water category:", category)

    print("\\nPercentage contribution of hardness")
    temporary = float(input("Enter temporary hardness (mg/L as CaCO3): "))
    permanent = float(input("Enter permanent hardness (mg/L as CaCO3): "))

    if temporary < 0 or permanent < 0:
        print("Hardness values cannot be negative.")
    elif temporary + permanent == 0:
        print("Both hardness values are zero; percentage cannot be calculated.")
    else:
        total = temporary + permanent
        print(f"Temporary hardness contribution = {temporary / total * 100:.2f}%")
        print(f"Permanent hardness contribution = {permanent / total * 100:.2f}%")
