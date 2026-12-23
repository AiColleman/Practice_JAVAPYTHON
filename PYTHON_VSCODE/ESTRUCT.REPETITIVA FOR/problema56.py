## Enunciado: Obtener la suma de los primeros N numeros naturales positivos.
# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un numero;
# luego, que el sistema realice el proceso para devolver la suma de los N primeros numeros.
# Entrada:                      Salida:
# Numero(n)                     Suma(s)

n = int(input("Ingrese un numero: "))
s = 0

for i in range(1,n+1):
    s = s + i

print(f"La suma de los {n} primeros numeros son: {s}")    
