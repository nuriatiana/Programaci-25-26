opcio=int(input("Tria entre 1 i 4:   "))

if opcio==1:
    a1=eval(input("a1= "))
    n=int(input("n= "))
    d=eval(input("d= "))
    
    iteracions=n
    
    n=1
    while n<=iteracions:
        an=a1+(n-1)*d
        print(round(an,2),end="   ")
        n=n+1
    
    
if opcio==2:
    an=eval(input("an= "))
    n=int(input("n= "))
    d=eval(input("d= "))
    
    iteracions=n
    
    n=1
    while n<=iteracions:
        a1=an-(n-1)*d
        print(round(a1,2),end="   ")
        n=n+1