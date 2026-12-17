
polymers = {
    "PVC": {
        "type": "Thermoplastic",
        "monomer": "Vinyl chloride",
        "properties": "Rigid, durable, and resistant to chemicals",
        "uses": "Pipes, cable insulation, flooring",
        "biodegradable": False
    },

    "PMMA": {
        "type": "Thermoplastic",
        "monomer": "Methyl methacrylate",
        "properties": "Transparent, lightweight, and weather resistant",
        "uses": "Acrylic sheets, lenses, signboards",
        "biodegradable": False
    },

    "TEFLON": {
        "type": "Thermoplastic",
        "monomer": "Tetrafluoroethylene",
        "properties": "Chemically inert, non-stick, and heat resistant",
        "uses": "Non-stick coatings, seals, chemical equipment",
        "biodegradable": False
    },

    "NYLON-6": {
        "type": "Thermoplastic",
        "monomer": "Caprolactam",
        "properties": "Strong, tough, and abrasion resistant",
        "uses": "Textiles, gears, engineering components",
        "biodegradable": False
    },

    "NYLON-6,6": {
        "type": "Thermoplastic",
        "monomer": "Hexamethylenediamine and adipic acid",
        "properties": "Strong, tough, and wear resistant",
        "uses": "Tyre cords, fabrics, machine parts",
        "biodegradable": False
    },

    "POLYESTER": {
        "type": "Thermoplastic (common PET)",
        "monomer": "Ethylene glycol and terephthalic acid",
        "properties": "Strong, crease resistant, and durable",
        "uses": "Fibres, bottles, films",
        "biodegradable": False
    },

    "PHENOL-FORMALDEHYDE RESIN": {
        "type": "Thermosetting",
        "monomer": "Phenol and formaldehyde",
        "properties": "Hard, heat resistant, and electrically insulating",
        "uses": "Electrical switches, handles, laminates",
        "biodegradable": False
    },

    "UREA-FORMALDEHYDE RESIN": {
        "type": "Thermosetting",
        "monomer": "Urea and formaldehyde",
        "properties": "Hard, rigid, and good electrical insulator",
        "uses": "Adhesives, moulded products, electrical fittings",
        "biodegradable": False
    },

    "BUNA-N": {
        "type": "Elastomer (synthetic rubber)",
        "monomer": "1,3-butadiene and acrylonitrile",
        "properties": "Oil and fuel resistant",
        "uses": "Oil seals, hoses, gaskets",
        "biodegradable": False
    },

    "BUNA-S": {
        "type": "Elastomer (synthetic rubber)",
        "monomer": "1,3-butadiene and styrene",
        "properties": "Good abrasion resistance and elasticity",
        "uses": "Tyres, footwear, conveyor belts",
        "biodegradable": False
    }
}

print("POLYMER IDENTIFICATION SYSTEM")
print("\nAvailable polymers:")

for name in polymers:
    print("-", name)

choice = input("\nEnter polymer name: ").strip().upper()

if choice in polymers:
    p = polymers[choice]

    print("\nPolymer:", choice)
    print("Classification:", p["type"])
    print("Monomer(s):", p["monomer"])
    print("Important properties:", p["properties"])
    print("Engineering applications:", p["uses"])
    print(
        "Biodegradable:",
        "Yes" if p["biodegradable"] else "No (generally)"
    )

else:
    print("Polymer not found in the database.")


print("\nBIODEGRADABLE POLYMER CHECK")

print("Examples of biodegradable polymers include PLA, PHB and PCL.")

name = input(
    "\nEnter a polymer to check: "
).strip().upper()

if name in ("PLA", "PHB", "PCL"):
    print(name, "is a biodegradable polymer.")

elif name in polymers:
    print(name, "is generally non-biodegradable.")

else:
    print("No classification is stored for this polymer.")
