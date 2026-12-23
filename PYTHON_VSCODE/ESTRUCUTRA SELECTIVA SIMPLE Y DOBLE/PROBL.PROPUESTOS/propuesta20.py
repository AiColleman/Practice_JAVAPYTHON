# Enunciado: Dada tres longitudes, si forman un triangulo, devolver el tipo de triangulo
# segun sus lados

longitud1 = int(input("Ingrese la primera longitud: "))
longitud2 = int(input("Ingrese la segunda longitud: "))
longitud3 = int(input("Ingrese la tercera longitud: "))

if longitud1 == longitud2 == longitud3:
    print("El triangulo es equilatero, todos los lados son iguales")
else:
    if longitud1 == longitud2:
        print("El triangulo es isoceles, dos lados son iguales")
    else:
        if longitud1 == longitud3:
            print("El triangulo es isoceles, dos lados son iguales")
        else:
            if longitud2 == longitud3:
                print("El triangulo es isoceles, dos lados son iguales")
            else:
                print("El triangulo es escaleno, son diferentes")m