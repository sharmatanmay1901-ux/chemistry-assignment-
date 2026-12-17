
import math

def calculate_vi(v40, v100):
    if v40 <= 0 or v100 <= 0:
        raise ValueError("Viscosities must be greater than zero.")

    L = 0.8353 * v100**2 + 14.67 * v100 - 216
    H = 0.1684 * v100**2 + 11.85 * v100 - 97

    if L <= H or H <= 0:
        raise ValueError("Invalid viscosity values for VI calculation.")

    if v40 <= H:
        N = (math.log10(H) - math.log10(v40)) / math.log10(v100)
        vi = ((10**N - 1) / 0.00715) + 100
    else:
        vi = ((L - v40) / (L - H)) * 100

    return vi


def read_lubricant(number):
    print(f"\nEnter details for lubricant {number}")

    v40 = float(input("Kinematic viscosity at 40 C (cSt): "))
    v100 = float(input("Kinematic viscosity at 100 C (cSt): "))
    flash = float(input("Flash point (C): "))
    fire = float(input("Fire point (C): "))
    cloud = float(input("Cloud point (C): "))
    pour = float(input("Pour point (C): "))

    vi = calculate_vi(v40, v100)

    return {
        "name": f"Lubricant {number}",
        "vi": vi,
        "flash": flash,
        "fire": fire,
        "cloud": cloud,
        "pour": pour
    }


print("LUBRICANT PROPERTY CALCULATOR")

try:
    first = read_lubricant(1)
    second = read_lubricant(2)

    print("\nRESULTS")

    for oil in (first, second):
        print(f"\n{oil['name']}:")
        print(f"Viscosity Index = {oil['vi']:.2f}")
        print(f"Flash point = {oil['flash']:.2f} C")
        print(f"Fire point = {oil['fire']:.2f} C")
        print(f"Cloud point = {oil['cloud']:.2f} C")
        print(f"Pour point = {oil['pour']:.2f} C")

        if oil["fire"] > oil["flash"]:
            print("Fire point is higher than flash point.")
        else:
            print("Warning: Fire point is not higher than flash point.")

    print("\nCOMPARISON")

    if first["vi"] > second["vi"]:
        print("Lubricant 1 has the higher viscosity index.")
    elif second["vi"] > first["vi"]:
        print("Lubricant 2 has the higher viscosity index.")
    else:
        print("Both lubricants have the same viscosity index.")

except ValueError as error:
    print("Input/calculation error:", error)
