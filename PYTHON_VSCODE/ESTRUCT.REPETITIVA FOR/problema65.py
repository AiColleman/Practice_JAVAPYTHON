# Enunciad: Dado un rango numerico entero(numero inicial y numero final), 
# obtener la cantidad de numeros positivos, negativos que existen en el rango.

# Analisis: Para la solucion de este problema se requiere que el usuario ingrese dos numeros
# enteros; luego, que el sistema devuelva la cantidad de numeros positivos y negativos.
# Entrada               # Salida
# Numero inicial(ni)   Cantidad de numeros positivos(cp)
# Numero final(nf)    Cantidad de numeros negativos(cn)

n1 = int(input("Ingrese el numero inicial: "))
n2 = int(input("Ingrese el numero final: "))

cp = 0
cn = 0

for i in range(n1,n2+1):
    if(i % 2 == 0):
        cp = cp + 1
    else:
        cn  += 1
print(f"La cantidad de numeros pares del rango de {n1} y {n2} son: {cp}")
print(f"La cantidad de numeros negativos del rango de {n1} y {n2} son: {cn}")