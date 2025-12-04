#P011_RO032_
#Dadas las dimensiones de un bloque rectangular, calcule las diagonales de las trescaras diferentes. Muestre el valor de la mayor diagonal.


from math import *

alcada= float(input("alcada = "))
planta= float(input("planta = "))
perfil= float(input("perfil = "))

#alcada=5
#planta=4
#perfil=3

d1 = sqrt(alcada**2 + planta**2)
print("d1 = ", d1)

d2 = sqrt(alcada**2 + perfil**2)
print("d2 = ", d2)

d3 = sqrt(planta**2 + perfil**2)
print("d3 = ", d3)

diagonal_max = max(d1, d2, d3)
print("\nDiagonals de les tres cares:")
print(f"d1 (cara alcada-planta) = {d1:.2f}")
print(f"d2 (cara alcada-perfil) = {d2:.2f}")
print(f"d3 (cara planta-perfil) = {d3:.2f}")
print(f"\nLa diagonal més gran és: {diagonal_max:.2f}")
