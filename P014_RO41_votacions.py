#P014_RO41_votacions
n = int(input("Nombre de persones a la votació: "))

vots_si = 0
vots_no = 0
vots_nuls = 0

i = 1
while i < n + 1:
    print ("vot",i,"=", end = " ")
    vot = int(input())
    if vot == 1:
        vots_si = vots_si + 1
    elif vot == 0:
        vots_no = vots_no + 1
    else:
        print("Opció errònia, vot nul")
        vots_nuls = vots_nuls + 1
    i = i + 1
print("total de vots: ", n)
print("total de vots a favor: ", vots_si)
print("total de vots en contra: ", vots_no)
print("total de vots nuls: ", vots_nuls)