import numpy as np

class Areas:
    def area_triangulo(self, base, altura):
        return (base * altura) / 2

    def area_rectangulo(self, base, altura):
        return base * altura

    def area_circulo(self, radio):
        return np.pi * (radio ** 2)
