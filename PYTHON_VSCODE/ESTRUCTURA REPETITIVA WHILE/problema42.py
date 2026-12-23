# Dado un rango de numeros enteros, obtener la cantidad de numeros enteros que
# contiene.
# Analisis: Para la solucion de este problema, se requiere que el usuario
# ingrese el numero inicial y final; luego, que el sistema procese y devuelva la 
# cantidad de numeros enteros que contiene el rango.

# Entrada: Numero Inicial(ni) ; Numero final(nf)
# Salida: Cantidad(c)

ni = int(input("Ingrese el numero inicial: "))
nf = int(input("Ingrese el numero final: "))
c = 0
ni += 1
while (ni < nf):
    c += 1
    ni += 1
print(f"La cantidad de numeros enteros es: {c}")