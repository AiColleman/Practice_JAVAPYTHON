# Enunciado:  Dado un rango de numeros enteros, obtener la cantidad de numeros pares e
# impares que contiene el rango, sin considerar los multiplos de 5.

n = int(input("Ingrese el valor inicial: "))
m = int(input("Ingrese el valor final: "))

i = 0
p = 0


v = n + 1
while (v < m):
    if (v % 5 != 0):
        if (v % 2 == 0):
            p += 1
        else:
            i += 1    
    v += 1
    
print(f"La cantidad de numeros pares es {p} ")
print(f"La cantidad de numeros impares es {i}")