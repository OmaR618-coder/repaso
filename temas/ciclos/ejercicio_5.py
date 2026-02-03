import math

def ejercicio_5():
  x = float(input("Ingrese el valor de X: "))
  tol = float(input("Ingrese la tolerancia: "))
  tan_1 = math.atan(x)
  print("valor real: ", tan_1)
  k=0
  serie = 0
  while True:
    serie += (-1)**k *(x**(2*k+1))/(2*k+1)
    k+=1
    error = math.fabs((tan_1 - serie)/tan_1)*100
    if error < tol:
      break
  print("Error: ", error)
  print("Aproximación", serie)
