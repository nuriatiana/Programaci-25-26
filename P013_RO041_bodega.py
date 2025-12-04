#P013_RO041_bodega.py
#Calcule el mayor valor de los pesos de n paquetes en una bodega. Estos datos ingresan uno a la vez dentro de un ciclo.
#Al inicio ingrese el valor de n para especificar la cantidad de ciclos que se realizarán

n = int(input("Ingressi la quantitat de paquets= "))
pes_maxim = 0
i = 1
while i <= n:
    print("pes del paquet ",i, "en kg:",end = " ")
    pes = int(input())
    if pes > pes_maxim:
        pes_maxim = pes
    i = i + 1
print("Pes màxim : ", pes_maxim, " kg")

# el mateix repte resolt amb for
pes_maxim = 0
for i in range(1,n+1) :
    print("pes del paquet ",i, " en kg: ", end = " ")
    pes = int(input())
    if pes > pes_maxim:
        pes_maxim = pes
    #i = i + 1
print("Pes màxim : ", pes_maxim, " kg")

