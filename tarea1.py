
anno = int(input("Por favor, introduce un año: "))

if anno % 4 == 0:
    if anno % 100 == 0:
        if anno % 400 == 0:
            print("El año", anno, "es un año bisiesto.")
        else:
            print("El año", anno, "no es un año bisiesto.")
    else:
        print("El año", anno, "es un año bisiesto.")
else:
    print("El año", anno, "no es un año bisiesto.")