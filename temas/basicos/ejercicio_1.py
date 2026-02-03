import math
def ejercicio_1():
    a=int(input("ingrese el valor de a: "))
    b=int(input("ingrese el valor de b: "))
    c=int(input("ingrese el valor de c: "))
    raiz = math.sqrt(b-a**2)
    x = raiz/c
    print("x =", x)