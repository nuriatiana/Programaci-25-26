#P020_RO043_exemple2

a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))
t = 0
if a < b or c <= b:
    t = a + b
else:
    t = b - c
    
print("a= ",a, "t= ",t)
print("b= ",b, "t= ",t)
