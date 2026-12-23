# Enunaciado: Obtenga el cociente y el residuo de una division mediante restas sucesivas, por
# ejemplo si el dividendo es 3989 y el divisor es 1247, entonces.
"""
            3989 - 1247 = 2742  R(1)
            2742 - 1247 = 1495  R(2)
            1495 - 1247 = 248  R(3)
            
"""
# Ya no se puede seguir restando, pues 248 es menor a 1247, entonces el cociente es el
# numero de veces restado (3) y el residuo es el ultimo numero obtenido (248).

# Analisis: Para la solucion de este problema se requiere que el usuario ingrese la temperatura
# luego, que el sistema verifique y determine el clima.

"""
        Entrada                     salida
        Numerador (n)               Cociente (c)
        Denominador (d)             Residuo (r)

"""

n = int(input("Ingrese el numerador: "))
d = int(input("Ingrese el denominador: "))

c = 0
while (n > d):
        n = n - d
        c += 1

r = n

print(f"El cociente es {c}")
print(f"El residuo es {r}")