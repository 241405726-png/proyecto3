#prog7
#Gael Espinoza Ochoa
p = 0
n = 0
for num in range (20):
    a = int(input("ingresa numero"))
    if a>0:
        p = p+1
    elif a<0:
        n = n+1

    print("positivos",p)
    print("negativos",n)