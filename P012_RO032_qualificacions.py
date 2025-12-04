#P011_RO032_qualificacions
#Dadas las tres calificaciones de un estudiante, encuentre y muestre la calificación mas alta.

nota1= int(input("nota1= "))
nota2= int(input("nota2= "))
nota3= int(input("nota3= "))

nota_max = max(nota1, nota2, nota3)
print(f"\nLa nota més gran és: {nota_max:.2f}")
   