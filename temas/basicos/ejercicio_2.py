import math
def ejercicio_2():
    n = int(input("Ingrese el valor de n: "))
    nfact = math.sqrt(2*math.pi)*math.e**(-n)*n**(n+.5)
    print("n! =", nfact)
    