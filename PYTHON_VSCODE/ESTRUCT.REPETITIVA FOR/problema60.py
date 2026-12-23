# Obtener suma de de pares e impares de los primeros N numeros enteros positivos.

# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un 
# numero; luego, que el sistema devuelva la suma de pares e impares.

# Entrada               # Salida
# Numero(n)            Suma de pares(sp)
#                      Suma de impares(si)

n = int(input("Ingrese un numero: "))
sp = 0
si = 0

for i in range(1,n+1):
    if(i % 2 == 0):
        sp += i
    else:
        si += i    
print(f"La cantidad de numeros pares es: {sp} ")
print(f"La suma de numeros impares es: {si}")        