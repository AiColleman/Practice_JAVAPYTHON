# Dado 3 longitudes, diga si forman un triangulo
# teorema: En todo triangulo cada lado es menor que la suma de los otros 2,
# pero mayor que su diferencia.

longitud1 = int(input("Ingrese la primera longitud: "))
longitud2 = int(input("Ingrese la segunda longitud: "))
longitud3 = int(input("Ingrese la tercera longitud: "))

if longitud1 < (longitud2 + longitud3) or longitud2 < (longitud1 + longitud3) or longitud3 < (longitud1 + longitud2):
    print("Si forman un triangulo")
else:
    print("No forman un triangulo") 