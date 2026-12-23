# Enunciado: Determine si un numero es capicua o no. Se dice que un numero capicua es aquel
# que al invertir sus cifras da el mismo numero, por ejemplo, 12321 invertido es 12321,
# entonces es un numero capicua.
# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un
# numero; luego, que el sistema verifique y determine si es o no capicua.

# Entrada: Numero(n)
# Salida: Respuesta(r) -ES CAPICUA  -NO ES CAPICUA

n = int(input("Ingrese un numero: "))
m = n
i = 0
while(m>0):
    d = m % 10
    i = i * 10 + d
    m = m // 10
    
if (n == i):
    print("ES CAPICUA")
else:
    print("NO ES CAPICUA")