try:
    peso = float(input("Cuánto pesas? (en kg): "))
    print(f"El peso ingresado es: {peso}")
except ValueError:
    print("Debes ingresar un número válido")
