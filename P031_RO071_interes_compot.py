#P031_RO071_interes_compot
"""
a: valor acumulado luego de n depósitos mensuales
p: valor de cada depósito mensual
x: valor nominal del interés mensual
n: número de depósitos mensuales realizados

"""

from math import*

#apartat a
p = 300
x = 0.04/12
n = 12*15
a = p * ((((1+x)**n)-1)/x)

print("El valor acumulat és: ",a)

#apartat b
x = 0.04/12
n = 12*20
a = 200000
p = a/((((1+x)**n)-1)/x)

print("Ha de transferir", p, "euros cada mes")