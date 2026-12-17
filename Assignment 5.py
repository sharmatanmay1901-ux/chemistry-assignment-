elements = [
    (1, "Hydrogen", "H"), (2, "Helium", "He"),
    (3, "Lithium", "Li"), (4, "Beryllium", "Be"),
    (5, "Boron", "B"), (6, "Carbon", "C"),
    (7, "Nitrogen", "N"), (8, "Oxygen", "O"),
    (9, "Fluorine", "F"), (10, "Neon", "Ne"),
    (11, "Sodium", "Na"), (12, "Magnesium", "Mg"),
    (13, "Aluminium", "Al"), (14, "Silicon", "Si"),
    (15, "Phosphorus", "P"), (16, "Sulfur", "S"),
    (17, "Chlorine", "Cl"), (18, "Argon", "Ar"),
    (19, "Potassium", "K"), (20, "Calcium", "Ca")
]

orbitals = [
    ("1s", 2, 1, "s"), ("2s", 2, 2, "s"), ("2p", 6, 2, "p"),
    ("3s", 2, 3, "s"), ("3p", 6, 3, "p"), ("4s", 2, 4, "s"),
    ("3d", 10, 3, "d"), ("4p", 6, 4, "p")
]

def configuration(z):
    remaining = z
    parts = []
    occupied = []
    for orbital, capacity, n, block in orbitals:
        if remaining <= 0:
            break
        electrons = min(remaining, capacity)
        parts.append(f"{orbital}{electrons}")
        occupied.append((n, block, electrons))
        remaining -= electrons
    return " ".join(parts), occupied

def element_details(z):
    name, symbol = elements[z - 1][1], elements[z - 1][2]
    config, occupied = configuration(z)
    period = max(item[0] for item in occupied)
    block = occupied[-1][1]
    valence = sum(e for n, b, e in occupied if n == period)

    if block == "d":
        classification = "Transition element"
    elif block == "f":
        classification = "Inner-transition element"
    else:
        classification = "Representative element"

    return name, symbol, config, period, block, valence, classification

print("ELECTRONIC CONFIGURATION AND PERIODIC PROPERTIES")
print("1. Search by atomic number")
print("2. Display first 20 elements")
choice = input("Enter choice: ").strip()

if choice == "1":
    try:
        z = int(input("Enter atomic number (1-20): "))
        if not 1 <= z <= 20:
            print("Please enter an atomic number from 1 to 20.")
        else:
            name, symbol, config, period, block, valence, classification = element_details(z)
            print("\\nElement:", name, "(", symbol, ")")
            print("Electronic configuration:", config)
            print("Period:", period)
            print("Block:", block)
            print("Valence electrons:", valence)
            print("Classification:", classification)
    except ValueError:
        print("Please enter a whole number.")
elif choice == "2":
    print("\\nAtomic No.  Element       Symbol  Configuration       Period  Block  Valence")
    for z in range(1, 21):
        name, symbol, config, period, block, valence, classification = element_details(z)
        print(f"{z:<12}{name:<14}{symbol:<8}{config:<21}{period:<8}{block:<7}{valence}")
else:
    print("Invalid choice.")