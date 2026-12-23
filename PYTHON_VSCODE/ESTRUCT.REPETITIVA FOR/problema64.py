# Escriba un algoritmo que calcule la suma de la siguiente serie, hasta el numero entero
# positivo N ingresado.
# 1/2+2/3+3/4+4/N, por ejemplo si N es 3 entonces 1/2+2/3+7/6=1.1666666666666667
# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un numero
# entero positivo; luego, que el sistema devuelva la suma de quebrados.
# Entrada               # Salida
# Numero(n)            Suma(s) - Resultado de la suma de los quebrados
n = int(input("Ingrese un numero entero positivo: "))
sq = 0

for i in range(1,n+1):
    sq = sq + i/(i+1)

print(f"La suma de quebrados es: {sq}")
    