#Aproximación de pi usando la serie leibniz
n=int(input("Número de termes a sumar= "))

suma = 0
signo = 1 #alterna entre +1 y -1

for i in range(n):
    termino = 1 / (2*i + 1)
    suma += signo * termino
    signo *= -1  #cambiar entre sumar y restar
    
pi_aprox = 4 * suma

print ("Aproximació de pi = ", pi_aprox)


#for i inrange(1,n+1)
#while i < n+1:
    #terme_n = i
    #if terme_n % 2 !=0
