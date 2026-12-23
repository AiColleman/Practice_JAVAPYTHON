# Enunciado: Dado un rango de numeros, determine cuantos numeros capicua hay.

n1 = int(input("VALOR 1: "))
n2 = int(input("VALOR 2: "))

kc = 0
knc = 0
c = " "
nc = " "
i = n1 + 1
while(i < n2):
    n = i
    a = i
    e = 0
    while (n > 0):
        d = n % 10
        e = e  * 10 + d
        n //= 10
    
    if (e == a):
        kc += 1
        c += str(e) + " "
        
    else:
        knc += 1
        nc += str(a) + " "
    
    i += 1

print(f"La cantidad de numeros capicuas son: {kc}")
print(f"La cantidad de numeros no capicuas son: {knc}")
print(f"Los numeros capicuas son: {c}")
print(f"Los numeros no capicuas son: {nc}")