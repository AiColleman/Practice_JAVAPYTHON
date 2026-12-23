## Enunciado: Dado el numero del mes y el año (cuatro digitos) de una fecha
# determinar en letras que mes es y cuantos dias tiene. Considerar que 
# febrero tiene 28 o 29 dias si el año es bisiesto, un año es bisiesto si es
# multiplo de 4, pero no de 100 y si de 400.

#Analisis: Para la solucion de este problema, se requiere que el usuario ingrese el 
# mes y el año; luego , que el sistema verifique y determine cuantos dias tiene y 
# el nombre del mes.

# Entrada: Mes(m), Año(a) ;           Salida: Dias(d), Mes letras (ml)

m = int(input("Ingrese el numero del mes: "))
a = int(input("Ingrese el año: "))

match  m:
    case 1:
        d = 31
        ml = "Enero"
    case 2:
        if a % 4 == 0 and (a % 100 != 0 or a % 400 == 0):
            d = 29
        else:
            d = 28
        ml = "Febrero"
    case 3:
        d = 31
        ml = "Marzo"
    case 4:
        d = 30
        ml = "Abril"
    case 5:
        d = 31
        ml = "Mayo"
    case 6:
        d = 30
        ml = "Junio"
    case 7:
        d = 31
        ml = "Julio"
    case 8:
        d = 31
        ml = "Agosto"
    case 9:
        d = 30
        ml = "Septiembre"
    case 10:
        d = 31
        ml = "Octubre"
    case 11:
        d = 30
        ml = "Noviembre"
    case 12:
        d = 31
        ml = "Diciembre"
    case _:
        d = 0
        ml = "Mes no valido"
print(d)
print(ml)   