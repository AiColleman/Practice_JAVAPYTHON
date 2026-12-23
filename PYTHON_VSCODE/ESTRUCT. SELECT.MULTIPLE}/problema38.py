# Enunciado: Dado el dia, mes y año, determine si es una fecha correcta,
# considere los años bisiestos.
# Analisis: Para la solucion de este problema se requiere que el usuario
# ingrese el dia, mes y año; luego que el sistema verifique y determine si el 
# el resultado es o no una fecha correcta.
"""
Entrada:                                 Salida:
Dia (d)                                 Respuesta (r)
Mes (m)
Año (a)
"""

d = int(input("Ingrese el dia: "))
m = int(input("Ingrese el mes: "))
a = int(input("Ingrese el año: "))

match m:
    case 1|3|5|7|8|10|12:
        dmax = 31
    case 4|6|9|11:
        dmax = 30
    case 2:
        if a % 4 ==0 and (a % 100 != 0 or a % 400 == 0):
            dmax = 29
        else:
            dmax = 28
    # case _:
    #     dmax = 0    
        
if (d > 0 and d <= dmax) and (m > 0 and m < 13) and (a > 0):
    r = "La fecha es correcta"
else:
    r = "La fecha es incorrecta"
print(r)        