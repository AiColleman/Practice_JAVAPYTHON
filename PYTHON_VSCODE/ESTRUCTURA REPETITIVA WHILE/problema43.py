## Dado un rango de numeros enteros, obtener la cantidad de numeros pares que
# contiene.

# Analisis:  Para la solucion de este problema se requiere que el usuario ingrese
# el numero inicial y final luego, que el sistema procese y devuelva la cantidad
# de numeros pares que contiene el rango.

## Entrada: Numero inicial (ni); Numero final(nf)
## Salida: Cantidad de pares(cp)

ni = int(input("Ingrese el numero inicial: "))
nf = int(input("Ingrese el numero final: "))
i = ni + 1
cp = 0
while (i < nf):
    if (i % 2 == 0):
        cp += 1
    i += 1
print(f"La cantidad de numeros pares es: {cp}")