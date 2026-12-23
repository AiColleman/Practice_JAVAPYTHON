# Enunciado: Al ingresar el numero de un mes, devolver la estacion del año de acuerdo a la siguiente tabla.
"""
       mes      estacion
        
        1,2,3       verano
        4,5,6      otoño
        7,8,9      invierno
        10,11,12    primavera
"""
# Analisis: para la solucion de este problema se requiere que el usuario ingrese el numero del mes; luego
# que el sistema verifique y determine la estacion..

# Entrada: Mes(m) ;  Salida: Estacion(e)

m = int(input("Ingrese el numero del mes: "))

match m:
    case 1 | 2 | 3:
        e = "verano"
    case 4 | 5 | 6:
        e = "otoño"
    case 7 | 8 | 9:
        e = "invierno"
    case 10 | 11 | 12:
        e = "primavera"
    case _:
        e = "mes no valido"
print(e)