print("IR FUNCTIONAL GROUP IDENTIFICATION")

print("\\nReference ranges:")
print("1. C=O: approximately 1650-1800 cm^-1")
print("2. O-H: 3200-3600 cm^-1")
print("3. C-H: 2850-3000 cm^-1")

try:
    peak = float(input("\\nEnter IR peak value (cm^-1): "))

    if peak <= 0:
        print("Peak value must be greater than zero.")
    elif 1650 <= peak <= 1800:
        print("Probable functional group: C=O (Carbonyl)")
    elif 3200 <= peak <= 3600:
        print("Probable functional group: O-H (Hydroxyl)")
    elif 2850 <= peak <= 3000:
        print("Probable functional group: C-H")
    else:
        print("No matching group in the given sample ranges.")
except ValueError:
    print("Please enter a valid numerical peak value.")