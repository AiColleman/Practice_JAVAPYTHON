# Enunciado: Dado un numero, determinar la cantidad de digitos pares que contiene.

# Analisis: Para la solucion de este problema se requiere que el usuario
# ingrese un numero entero, luego, que el sistema verifique y devuelva la cantidad de 
# digitos enteros que contiene el numero.

# Entrada:  Numeros(n)
# Salida: Cantidad de digitos pares(c)

n = int(input("Ingrese un numero: "))
c = 0

while (n > 0):
    d = n % 10
    if (d % 2 == 0):
        c += 1
    n = n // 10
print(f"La cantidad de digitos pares es: {c}")