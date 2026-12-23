#Enunciado: Elabore un algoritmo que resuelva una ecuacion de primer grado
# ax + b = ;  x = -b/a
#considerar, si a es diferente a cero no es una ecuacion de primer grado.
# Analisis: Para la solucion de este problema se requiere que el usuario ingrese el valor de
# a y b, luego que el sistema verifique y determine el valor de x.

# Entrada: coeficiente a (a); termino independiente b (b)
# Salida: raiz x (x)

a = int(input("Ingrese el valor de a: "))
b = int(input("Ingrese el valor de b: "))

# if a != 0:
#     x = -b/a
#     print("El valor de x es: ", x)
    
    
# else:
#     x = 0
#     print("No es una ecuacion de primer grado", x)

if  0 > a > 0:
    
    x = -b/a
    print("El valor de x es: ", x)
else:
    x = 0
    print("No es una ecuacion de primer grado", x)