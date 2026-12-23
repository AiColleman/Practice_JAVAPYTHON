# Enunciado: Al ingresar el dia y el numero de un mes, devolver la estacion del año 
# de acuerdo a la siguiente tabla.
"""
            Estacion        Tiempo
            verano          del 21 de diciembre al 20 de marzo
            otoño           del 21 de marzo al 21 de junio
            invierno        del 22 de junio al 22 de septiembre
            primavera       del 23 de septiembre al 20 de diciembre
"""

# Analisis: para la solucion de este problema, se requiere que el usuario ingrese el dia
# y el mes; luego que el sistema verifique y devuelva la estacion.

# Entrada: Dia(d), Mes(m);      Salida: Estacion(e)

d = int(input("Ingrese el dia: "))
m = int(input("Ingrese el numero del mes: "))

match m:
    case 1|2|3:
        e = "La estacion es verano"
        if ( m  == 3 and d >= 21):
            
            e = "La estacion es otoño"
    case 4|5|6:
        e = "La estacion es otoño"
        if (m == 6 and d > 22):
            e = "La estacion es invierno"
    case 7|8|9:
        e = "La estacion es invierno"
        if (m == 9 and d > 23):
            e = "La estacion es primavera"
    case 10|11|12:
        e = "La estacion es primavera"
        if (m == 12 and d > 20):
            e = "La estacion es verano"
    case _:
        e = "El mes ingresado no es valido"   

print(e)    