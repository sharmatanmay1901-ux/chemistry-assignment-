print("WAVELENGTH CONVERSION FOR IR SPECTROSCOPY")

wavelength_um = float(input("Enter wavelength in micrometres (micrometers): "))

if wavelength_um <= 0:
    print("Wavelength must be greater than zero.")
else:
    speed_of_light = 3.0e8  # metres per second
    wavelength_m = wavelength_um * 1.0e-6
    frequency = speed_of_light / wavelength_m
    wavenumber = 10000 / wavelength_um  # cm^-1

    print(f"Frequency = {frequency:.6e} Hz")
    print(f"Wavenumber = {wavenumber:.2f} cm^-1")