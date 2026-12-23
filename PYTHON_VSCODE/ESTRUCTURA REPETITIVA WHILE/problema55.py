# Enunciado: Dado un numero entero en base 10, convertir el numero a otra base
# menor que 10.

# Analisis: Para la solucion de este problema se requiere que el usuario ingrese el numero
# entero y la base a convertir; luego, que el sistema devuelva el numero convertido a
# su nueva base.

"""
            Entrada                         Salida      
            Numero(n)                       Numero convertido(r)
            Base(b
"""

n = int(input("Ingrese un numero: "))
b = int(input("Ingrese la base a convertir: "))

i = 0
r = 0

while(n > 0):
    d = n % b
    n //= b
    i = i * 10 + d

while(i > 0):
    d = i % 10
    i //= 10
    r = r * 10 + d
    
print()
print(f"El numero convertido es: {r}")
    
        