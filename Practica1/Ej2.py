#Rosas Calizaya Astrid.F P1 Ej2

class EcuacionLineal:
    def __init__(self, a, b, c, d, e, f):
        self._a, self._b, self._c, self._d, self._e, self._f = a, b, c, d, e, f
    
    
    def get_a(self): return self._a
    def get_b(self): return self._b
    def get_c(self): return self._c
    def get_d(self): return self._d
    def get_e(self): return self._e
    def get_f(self): return self._f
    
    def tiene_solucion(self):
        return (self._a * self._d - self._b * self._c) != 0
    
    def get_x(self):
        det = self._a * self._d - self._b * self._c
        return (self._e * self._d - self._b * self._f) / det
    
    def get_y(self):
        det = self._a * self._d - self._b * self._c
        return (self._a * self._f - self._e * self._c) / det



def main():
    datos = input("Ingrese a, b, c, d, e, f: ").split()
    a, b, c, d, e, f = map(float, datos)
    
    ec = EcuacionLineal(a, b, c, d, e, f)
    
    if ec.tiene_solucion():
        print(f"x = {ec.get_x():.2f}, y = {ec.get_y():.2f}")
    else:
        print("La ecuación no tiene solución")


if __name__ == "__main__":
    main()
    
    