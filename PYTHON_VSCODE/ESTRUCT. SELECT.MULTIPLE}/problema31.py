# Enunciado: Dado la nota promedio de un alumno, obtener la categoria
# segun la siguiente tabla.

"""
        promedio        categoria
        entre 0 y 5      pesimo
        entre 6 y 10     malo
        entre 11 y 14     regular
        entre 15 y 17     bueno
        entre 18 y 20     excelente
"""
# Analisis: para la solucion de este problema se requiere que el usuario ingrese el promedio, luego, 
# que el sistema verifique y devuelva categoria.

# ENTRADA: promedio(p);         SALIDA: Categoria(c)
 
p = float(input("Ingrese el promedio: "))

# match p:
#     case 0|1|2|3|4|5:   # | ES EL OR Y TAMBIEN SE PUEDE USAR CONDICIONALES EN LOS CASE A DIFERENCIA EN JAVA.
#             c = "Pesimo"
#     case 6|7|8|9|10:
#             c = "Malo"
#     case 11|12|13|14:
#             c = "Regular"
#     case 15|16|17:
#             c = "Bueno"
#     case 18|19|20:
#             c = "Excelente"
#     case _:
#             c = "NUMERO DE MES INVALIDO"

# print(c)   

match p:
        case _ if p >= 0 and p <= 5:
                c = "pesimo"
        case _ if p >=6 and p<= 10:
                c =  "malo"        
        case _ if p >= 11 and p<=14:
                c = "El promedio es regular"
        case _ if p >= 15 and p<=17:
                c = "El promedio es buenoo"                
        case _ if p >=18 and p <=20:
                c = "El promedio es excelente"       
        case _:
                c= "El numero del mes es invalido BURRO"         
print(c)                