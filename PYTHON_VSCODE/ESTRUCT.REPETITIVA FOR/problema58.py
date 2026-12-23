#  Enunciado: Dado un rango de numeros enteros, obtener la cantidad de numeros
# pares que contiene.

# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese 
# el numero inicial y final luego, que el sistema realice el proceso para devolver
# la cantidad de numeros pares que hay entre ellos.
# Entrada:                      Salida:
# Numero(n1)                    Cantidad(cp) 
# Numero(n2)

n1 = int(input("Ingrese el primer numero: "))
n2 = int(input("Ingrese el segundo numero: "))
cp = 0

a = n1 + 1
for i in range(a, n2):
    if (i % 2 == 0):
        cp += 1
print(f"La cantidad de numeros pares son {cp}")        