# Enunciado: Dado un numero, determine si es un numero primo, recuerde que un numero primo es
# aquel que solo es divisible por 1 y por si mismo.

# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un numero;
# luego, que el sistema determine si es primo.

"""
            Entrada                 Salida
            Numero(n)               Respuesta(r); -ES PRIMO ; -NO ES PRIMO
"""
n = int(input("Ingrese un numero: "))

b = True
i = 2
while i <= n // 2:
    if n % i ==0:
        b = False
        break
    i += 1

if (b):
    print(f"{n} - ES PRIMO")
else:
    print(f"{n} - NO ES PRIMO")