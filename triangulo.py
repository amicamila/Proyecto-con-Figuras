from figura import Figura
import math

class Triangulo(Figura):
    def __init__(self, lado1, lado2, lado3):
        self.lad1 = lado1
        self.lad2 = lado2
        self.lad3 = lado3

    def area(self):
        ar = (self.lad1 + self.lad2 + self.lad3) / 2
        return math.sqrt(ar * (ar - self.lad1) * (ar - self.lad2) * (ar - self.lad3))

    def perimetro(self):
        return self.lad1 + self.lad2 + self.lad3