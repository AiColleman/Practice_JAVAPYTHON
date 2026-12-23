# Dado un rango de numeros enteros, obtener la cantidad de numeros enteros que contiene.

# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese 
# dos numeros enteros; luego, que el sistema realice el proceso para devolver 
# la cantidad de numeros enteros que hay entre ellos.

# Entrada:                      Salida:
# Numero(n1)                    Cantidad(c)
# Numero(n2)

n1 = int(input("Ingrese el primer numero: "))
n2 = int(input("Ingrese el segundo numero: "))
c = 0
i = n1 +1
for a in range(i,n2):
    c = c + 1

print(f"La cantidad de numeros son: {c}")