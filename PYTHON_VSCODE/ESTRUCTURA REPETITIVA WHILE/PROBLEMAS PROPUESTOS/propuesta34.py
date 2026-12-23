# Enunciado: Dado un numero, determinar cuantos digitos 0 contiene.

n = int(input("Ingrese un numero: "))
m = n
c = 0

while(n>0):
    d = n % 10; ## saca el ultimo digito
    if (d == 0):
        c += 1
    n //= 10;    
    
    
print(f"La cantidad de ceros de {m} es {c}")