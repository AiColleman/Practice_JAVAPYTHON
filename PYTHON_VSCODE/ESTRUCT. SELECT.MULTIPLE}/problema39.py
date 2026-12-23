# Enunciado: Dado una fecha valida, halle la fecha del siguiente dia.
# Analisis: para la solucion de este problema, se requiere que el usuario ingrese
# el dia, mes y año; luego, que el sistema devuelva la fecha del sgte dia.
"""
Entrada:                    Salida:
dia (d)                      dia (d)
mes (m)                      mes (m)
año (a)                      año (a)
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
    case _:
        dmax = 0    
d +=1        
        
if d > dmax:
    d = 1
    m = m + 1
    if m > 12:
        m = 1
        a = a + 1
else:
    d = d + 1
print(d)
print(m)
print(a)
