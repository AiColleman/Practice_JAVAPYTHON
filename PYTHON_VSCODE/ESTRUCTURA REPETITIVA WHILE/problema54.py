# Enunciado:  Dado un numero y su base, determine si el numero pertenece a la base
# ingresada. Recuerde que un numero pertenece a una base si sus digitos son
# menores a su base.

# Analisis: Para la solucion de este problema se requiere que el usuario ingrese
# un numero; luego que el sistema verifique y determine si pertenece a la base.

"""
        Entrada                         Salida
        Numero(n)                       Respuesta(r); -BASE CORRECTA  -BASE INCORRECTA
        Base(b)
"""

n = int(input("Ingrese un numero: "))
b = int(input("Ingrese la base: " ))

l = True
while(n>0):
    d = n % 10
    n //= 10
    if(d >= b):
        l = False
        break

if (l):
    print(" La base es correcta")
else:
    print("La base es incorrecta")