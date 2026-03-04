#Rosas Calizaya Astrid.F P1 Ej1

import time
import random

class Cronometro:
    def __init__(self):
        self._inicia = time.time()
        self._finaliza = 0
    
    def get_inicia(self):
        return self._inicia
    
    def get_finaliza(self):
        return self._finaliza
    
    def iniciar(self):
        self._inicia = time.time()
    
    def detener(self):
        self._finaliza = time.time()
    
    def lapso_de_tiempo(self):
        return (self._finaliza - self._inicia) * 1000



print("Generando 100,000 números...")
numeros = [random.randint(0, 1000000) for _ in range(100000)]

crono = Cronometro()

print("Iniciando ordenación con método rápido (sorted)...")
crono.iniciar()

numeros_ordenados = sorted(numeros)  

crono.detener()

tiempo_ms = crono.lapso_de_tiempo()
print(f"Tiempo transcurrido: {tiempo_ms:.2f} ms")
print(f"Tiempo transcurrido: {tiempo_ms/1000:.2f} segundos")
print(f"Primeros 10 números: {numeros_ordenados[:10]}")

