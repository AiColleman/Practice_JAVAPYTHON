# Enunciado: Calcular la suma y el producto de los N primeros numeros naturales,
# multiplos de 3.

n = int(input("Ingrese un numero: "))

s = 0
p = 1
c = 1
while (c < n):
    if (c % 3 == 0):
        s = s + c
        p = p * c
        
    c += 1
    
print(f"La suma es {s} y el producto es {p}, de multiplos de 3")