#A1_truita_patates.py

#inicialitzar variables
num_pers= 4
num_ous= 0
num_patates= 0
num_cebes= 0

amb_sal= True
amb_ceba= True
amb_oli= True

num_patates = (num_pers + 1)
num_ous = (num_pers + 2)

print("Per a fer una truita per a", num_pers, "necessitem")
print("  ", num_ous, "ous")
print("  ",num_patates, "patates")


#si hi volem sal
if amb_sal ==True:
    print("   sal")
    
#si volem ceba
if amb_ceba ==True:
    num_cebes = 1
    print("  ",num_cebes, "ceba")

#oli obligatori
if amb_oli ==True:
    print("   oli d'oliva")

#Comencem a cuinar
print("Comencem a cuinar")

#Pelar i tallar patates
for i in range (1, num_patates):
    print("pelem i tallem la patata", i)

#escalfa l'oli i fregeix les patates
print("En una paella, aboca suficient oli per cobrir les patates. ")
print("Quan l'oli estigui calent, afageix les patates.")

#Trencar i batre els ous
print("Mentre cuinem les patates, trenca i bat els ous")
for i in range (1, num_ous):
    print("Trenca i posa al bol l'ou", i)

#Afegir sal
if amb_sal==True:
    print("Afageix la sal als ous")
    
#Treure les patates de la paella
if amb_ceba==True:
    print("Talla la ceba i fregeix-la")
    print("Barregem les patates amb la ceba i els ous")

#Cuinar la truita

print("Aboquem la barreja a la paella.")
print("   -Cuina durant 5 minuts.")
print("   -Amb compte, gira-la.")
print("   -Cuina durant 5 minuts més.")

#Servim-la
print("Treu la truita de la paella i serveix-la")
print("Ara la està llesta per menjar!")


    






    
