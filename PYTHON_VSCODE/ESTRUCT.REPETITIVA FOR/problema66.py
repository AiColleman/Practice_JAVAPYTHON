# Enunciado: Hallar cuantos multiplos de M hay en un rango de numeros enteros.
# Analisis: Para la solucion de este problema se requiere que el usuario ingrese tres numeros
# inicial, final y el numero multiplo; luego, que el sistema devuelva la cantidad de multiplos
# que hay en el rango.
# Entrada               # Salida
# Numero inicial(ni)   Cantidad(c)
# Numero final(nf)
# Numero multiplo(m)

ni = int(input("Ingrese el numero inicial: "))
nf = int(input("Ingrese el numero final: "))
m = int(input("Ingrese el numero multiplo: "))

cm = 0
cs = " "
for i in range(ni+1,nf):
    if (i % m == 0):
        cm += 1
        cs += str(i) + " "
        
print(f"La cantidad de multiplos de {m} en el rango de {ni} y {nf} son: {cm}")        
print(f"los numeros multiplo de {m} son: {cs}")
