## obtener la suma de los primeros N numeros naturales positivos.

# Analisis: Para la solucion de este problema se requiere que el usuario
# ingrese un numero; luego, que el sistema realice el proceso para devolver la suma de
#  los N primeros numeros.

# Entradaa: Numero(n);          Salida: Suma(s)

n = int(input("Ingrese un numero: "))
s = 0
c = 0
while (c <= n):
    s = s + c
    c += 1
    
print(f"La suma de los primeros {n} numeros es: {s}")    