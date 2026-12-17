print("LIME-SODA SOFTENING CALCULATOR")

volume = float(input("Enter volume of water to be treated (litres): "))
ca_temp = float(input("Temporary calcium hardness (mg/L as CaCO3): "))
mg_temp = float(input("Temporary magnesium hardness (mg/L as CaCO3): "))
ca_perm = float(input("Permanent calcium hardness (mg/L as CaCO3): "))
mg_perm = float(input("Permanent magnesium hardness (mg/L as CaCO3): "))

values = [volume, ca_temp, mg_temp, ca_perm, mg_perm]

if any(x < 0 for x in values) or volume == 0:
    print("Invalid input. Values must be non-negative and water volume must be above zero.")
else:
    # Lime requirement as CaCO3 equivalent:
    # Ca temporary + 2(Mg temporary) + Mg permanent
    lime_as_caco3 = ca_temp + 2 * mg_temp + mg_perm

    # Soda requirement as CaCO3 equivalent:
    # Calcium permanent + magnesium permanent
    soda_as_caco3 = ca_perm + mg_perm

    # Convert CaCO3 equivalent to actual chemicals:
    # Ca(OH)2 factor = 74/100; Na2CO3 factor = 106/100
    lime_mg_per_l = lime_as_caco3 * 74 / 100
    soda_mg_per_l = soda_as_caco3 * 106 / 100

    lime_kg = lime_mg_per_l * volume / 1_000_000
    soda_kg = soda_mg_per_l * volume / 1_000_000

    print(f"Pure lime [Ca(OH)2] required = {lime_mg_per_l:.2f} mg/L")
    print(f"Pure soda [Na2CO3] required = {soda_mg_per_l:.2f} mg/L")
    print(f"Total lime required = {lime_kg:.4f} kg")
    print(f"Total soda required = {soda_kg:.4f} kg")

print("\\nWATER-SOFTENING METHODS")
print("1. Lime-Soda Process")
print("   Principle: Lime and soda react with dissolved calcium and magnesium salts")
print("   to form insoluble precipitates that can be removed.")
print("   Advantage: Economical for treating large quantities of hard water.")

print("\\n2. Zeolite Process")
print("   Principle: Sodium zeolite exchanges sodium ions for calcium and magnesium ions.")
print("   Advantage: Produces water with low residual hardness and is easy to operate.")

print("\\n3. Ion-Exchange Process")
print("   Principle: Ion-exchange resins remove dissolved cations and anions from water.")
print("   Advantage: Can produce highly demineralized water.")#!/usr/bin/python3

import time
 
t = time.localtime(time.time())
localtime = time.asctime(t)
str = "Current Time:" + time.asctime(t)
 
print(str)