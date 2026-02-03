def ejercicio_4():
  A = int(input("Ingrese el valor de A: "))
  B = int(input("Ingrese el valor de B: "))
  C = int(input("Ingrese el valor de C: "))
  d = B**2-4*A*C
  if d > 0:
    print("La gráfica es una hipérbola")
  elif d==0:
    if A==0 and C==0:
      print("La gráfica ess una recta")
    else:
      print("La gráfica es una parábopla")
  elif d < 0:
    if A==0 and C==0:
      print("La gráfica ess una circunferencia")
    else:
      print("La gráfica es una elipse")