# Elabore un algoritmo que obtenga las raices reales de una ecuacion de segundo grado
# ax^2 + bx + c = 0; 
# x1 = (-b + raiz(b^2 - 4ac))/2a ;    x2 = (-b - raiz(b^2 - 4ac))/2a

# considerar que a es diferente a cero (a != 0), para poder dividir
#considerar b^2 - 4 ac != 0, para obtener la raiz cuadrada

# analisis:  para la solucion de este problema se requiere que el usuario ingrese el valor de a, 
# b y c ; luego que el sistema verifique y determine el valor de x1 y x2.

# Entrada: coeficiente a (a), coeficienteb (b) y termino independiente c (c)
# Salida: Primera raiz x() ; segunda raiz x (x2)

import math as g


a = int(input("Ingrese el coeficiente  a: "))
b = int(input("Ingrese el coeficiente b: "))
c = int(input("Ingrese el termino independiente c: "))

d = b**2 - 4*a*c 
if a != 0 and d >= 0:
    x1 = (-b + g.sqrt(b**2 - 4*a*c))/2*a 
    x2 = (-b - g.sqrt(b**2 - 4*a*c))/2*a
    print("primera raiz: ", x1)
    print("segunda raiz: ", x2)
    
else:
    print("Error")     















