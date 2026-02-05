from temas.basicos.ejercicio_1 import ejercicio_1
import temas.basicos.ejercicio_2 as fn
import temas.listas.ejercicio_3 as fn1
import temas.condicionales.ejercicio_4 as fn2
import temas.ciclos.ejercicio_5 as fn3
from temas.graficas.ejercicio_6 import ejercicio_6
from poo.clases.ejercicio1_poo import Ejercicio1
from poo.clases.ejercicio2_poo import Ejercicio2

def menu_principal():
    while True:
        print("Menú Principal")
        print("1)  Ejercicio 1")
        print("2)  Ejercicio 2")
        print("3)  Ejercicio 3")
        print("4)  Ejercicio 4")
        print("5)  Ejercicio 5")
        print("6)  Ejercicio 6")
        print("7)  Ejercicio 7")
        print("8)  Salir")
        op = int(input("Eliga opción: "))
        match(op):
            case 1:
                #ejercicio_1()
                test = Ejercicio1()
                test.leerDatos()
                test.realizarCalculo()
                test.mostrarResultado()


            case 2:
                #fn.ejercicio_2()
                test = Ejercicio2()
                test.leerDatos()
                test.realizarCalculo()
                test.mostrarResultado()
                
            case 3:
                fn1.ejercicio_3()
            case 4:
                fn2.ejercicio_4()
            case 5:
                fn3.ejercicio_5()
            case 6:
                ejercicio_6()
            case 7:
                pass
            case 8:
                break
            case _:
                print("Opción no válida")