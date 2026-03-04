#Rosas Calizaya Astrid.F P1 Ej3

class EcuacionCuadratica:
    def __init__(self, a, b, c):
        self._a, self._b, self._c = float(a), float(b), float(c)
    
    
    def get_a(self): return self._a
    def get_b(self): return self._b
    def get_c(self): return self._c
    
    
    def set_a(self, a): self._a = float(a)
    def set_b(self, b): self._b = float(b)
    def set_c(self, c): self._c = float(c)
    
    def get_discriminante(self):
        return self._b**2 - 4*self._a*self._c
    
    def get_raiz1(self):
        d = self.get_discriminante()
        return 0 if d < 0 else (-self._b + d**0.5)/(2*self._a)
    
    def get_raiz2(self):
        d = self.get_discriminante()
        return 0 if d < 0 else (-self._b - d**0.5)/(2*self._a)


print("=== ECUACIONES CUADRÁTICAS ===")
for i in range(3):
    a, b, c = map(float, input(f"Ingrese a, b, c: ").split())
    ec = EcuacionCuadratica(a, b, c)
    d = ec.get_discriminante()
    
    if d > 0:
        print(f"La ecuación tiene dos raíces {ec.get_raiz1():.6f} y {ec.get_raiz2():.6f}")
    elif d == 0:
        print(f"La ecuación tiene una raíz {ec.get_raiz1():.6f}")
    else:
        print("La ecuación no tiene raíces reales")
    print()