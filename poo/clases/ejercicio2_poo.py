import math

class Ejercicio2():
    def __init__(self):
        self.n == 0
        self.nfact == 0
    
    def leerDatos(self):
        self.n = int(input("Ingrese el valor de n: "))

    def realizarCalculo(self):
        self.nfact = math.sqrt(2*math.pi)*math.e**(-self.n)*self.n**(self.n+.5)

    def mostrarResultado(self):
        print("n! =", self.nfact)