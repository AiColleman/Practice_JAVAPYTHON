# Enunciado: Obtener la cantidad de los primeros N numeros multiplos de 5.
# Analisis: Para la solucion de este problema se requiere que el usuario ingrese
# un numero; luego, que el sistema devuelva la cantidad de numeros multiplos de 5.

# Entrada: Numero(n)

# Salida: Cantidad(c)

n = int(input("Ingrese un numero: "))
s = 1
c = 0

while (s <= n):
    if (s % 5 == 0):
        c += 1
    s += 1
print(f"La cantidad de numeros multiplos de 5 es: {c}")
