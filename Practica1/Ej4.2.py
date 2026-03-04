#Rosas Calizaya Astrid.F
#POO


import math

class Estadistica:
    def __init__(self):
        self._datos = []
    
    
    def get_datos(self):
        return self._datos
    
    def set_datos(self, datos):
        self._datos = [float(x) for x in datos]
    
    def promedio(self):
        return sum(self._datos) / len(self._datos)
    
    def desviacion(self):
        prom = self.promedio()
        suma = sum((x - prom) ** 2 for x in self._datos)
        return math.sqrt(suma / (len(self._datos) - 1))



print("Ingrese 10 números:")
entrada = input().split()

stats = Estadistica()
stats.set_datos(entrada[:10])

if len(stats.get_datos()) == 10:
    print(f"El promedio es {stats.promedio():.2f}")
    print(f"La desviación estándar es {stats.desviacion():.5f}")
else:
    print("Debe ingresar 10 números")
    
    