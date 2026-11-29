def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc


try:
    peso = float(input("Cuánto pesas? (en kg): "))
    altura = float(input("Cuánto medís? (en metros): "))

except ValueError:
    print("Debes ingresar valores numéricos")

else:
    if peso <= 0 or altura <= 0:
        print("El peso y la altura deben ser mayores a cero")

    else:
        resultado = calcular_imc(peso, altura)
        print(f"Tu IMC es: {resultado:.2f}")
