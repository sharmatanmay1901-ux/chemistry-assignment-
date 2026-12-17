# Engineering Chemistry Python Assignments

This repository contains a collection of eight Python scripts developed for Engineering Chemistry calculations, material identification, and spectroscopy analysis.

## Prerequisites

*   **Python 3.x** installed on your system.
*   No external libraries are required (only built-in modules such as `math` and `time` are used).

## How to Run

Open your terminal or command prompt, navigate to the folder containing these files, and run any script using Python. Note that filenames with spaces must be enclosed in quotes:

```bash
python "Assignment 1.py"
```

---

## Assignments Overview

### 1. Water Hardness Calculator (`Assignment 1.py`)
Calculates the total hardness of a water sample using EDTA titration data, classifies the water category, and computes the percentage contribution of temporary and permanent hardness.
*   **Inputs:** Volume of EDTA consumed (mL), molarity of EDTA (mol/L), volume of water sample (mL), and temporary/permanent hardness values.
*   **Formula:**
    $$\text{Total Hardness} = \frac{V \times M \times 100000}{S} \text{ (mg/L as } CaCO_3\text{)}$$
*   **Categories:** Soft ($<60$), Moderately hard ($60-120$), Hard ($121-180$), and Very hard ($>180$ mg/L).

### 2. Lime-Soda Softening Calculator (`assignment 2.py`)
Determines the amount of pure lime ($Ca(OH)_2$) and soda ($Na_2CO_3$) required to soften a given volume of hard water, and displays an overview of common water-softening methods (Lime-Soda, Zeolite, and Ion-Exchange).
*   **Inputs:** Volume of water (L), temporary & permanent calcium hardness, and temporary & permanent magnesium hardness (mg/L as $CaCO_3$).
*   **Formulas (as $CaCO_3$ equivalents):**
    *   $\text{Lime} = Ca_{\text{temp}} + 2(Mg_{\text{temp}}) + Mg_{\text{perm}}$ (multiplied by $\frac{74}{100}$ for pure lime)
    *   $\text{Soda} = Ca_{\text{perm}} + Mg_{\text{perm}}$ (multiplied by $\frac{106}{100}$ for pure soda)
*   **Note:** This script also prints the current system time at the end of its execution.

### 3. Lubricant Property Calculator (`Assignment 3.py`)
Calculates the Viscosity Index (VI) for two lubricants, validates their flash and fire points, and compares which lubricant has the higher VI.
*   **Inputs:** Kinematic viscosities at $40^\circ\text{C}$ and $100^\circ\text{C}$ (cSt), flash point, fire point, cloud point, and pour point ($^\circ\text{C}$) for two lubricants.
*   **Outputs:** Viscosity Index, property summary, flash/fire point safety check, and VI comparison.

### 4. Polymer Identification System (`assignment 4.py`)
An interactive lookup tool that provides details about 10 common engineering polymers (including PVC, PMMA, Teflon, Nylon-6, Nylon-6,6, Polyester, Phenol-Formaldehyde Resin, Urea-Formaldehyde Resin, Buna-N, and Buna-S).
*   **Features:**
    *   Displays classification (Thermoplastic, Thermosetting, or Elastomer), monomers, key properties, engineering uses, and biodegradability.
    *   Includes a separate biodegradability check for common biodegradable polymers (`PLA`, `PHB`, and `PCL`).

### 5. Electronic Configuration & Periodic Properties (`Assignment 5.py`)
Generates electronic configurations and periodic properties for the first 20 elements (Hydrogen to Calcium).
*   **Features:**
    *   **Option 1:** Search for a specific element by atomic number ($1-20$).
    *   **Option 2:** Display a formatted table of all 20 elements showing their name, symbol, electronic configuration, period, block, valence electrons, and classification.

### 6. Wavelength Conversion for IR Spectroscopy (`assignment 6.py`)
Converts an infrared wavelength from micrometres ($\mu\text{m}$) into frequency ($\text{Hz}$) and wavenumber ($\text{cm}^{-1}$).
*   **Inputs:** Wavelength in $\mu\text{m}$.
*   **Formulas:**
    $$\nu = \frac{c}{\lambda}, \quad \bar{\nu} = \frac{10000}{\lambda_{\mu\text{m}}}$$

### 7. Beer-Lambert Law Calculator (`assignment 7.py`)
Calculates the molar concentration of a solution from its absorbance, molar absorptivity, and path length.
*   **Inputs:** Absorbance ($A$), molar absorptivity ($\epsilon$), and path length ($l$ in cm).
*   **Formula:**
    $$A = \epsilon c l \implies c = \frac{A}{\epsilon l}$$

### 8. IR Functional Group Identification (`assignment 8.py`)
Identifies probable functional groups based on a given infrared (IR) spectroscopy peak value ($\text{cm}^{-1}$).
*   **Reference Ranges:**
    *   $C=O$ (Carbonyl): $1650 - 1800 \text{ cm}^{-1}$
    *   $O-H$ (Hydroxyl): $3200 - 3600 \text{ cm}^{-1}$
    *   $C-H$: $2850 - 3000 \text{ cm}^{-1}$

---

## Author
*   Created as part of the Engineering Chemistry Python Programming coursework.