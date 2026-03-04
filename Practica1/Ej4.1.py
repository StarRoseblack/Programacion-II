#Rosas Calizaya Astrid.F
#Programacion Modular Estructurada

import math

def promedio(datos):
    return sum(datos) / len(datos)

def desviacion(datos):
    prom = promedio(datos)
    suma = sum((x - prom) ** 2 for x in datos)
    return math.sqrt(suma / (len(datos) - 1))


print("Ingrese 10 números:")
numeros = list(map(float, input().split()))

if len(numeros) == 10:
    print(f"El promedio es {promedio(numeros):.2f}")
    print(f"La desviación estándar es {desviacion(numeros):.5f}")
else:
    print("Debe ingresar 10 números")
    
    