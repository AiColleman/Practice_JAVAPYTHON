# Enunciado: Al ingresar un numero entre 1 y 4 devolver la estacion del año de acuerdo
# a la siguiente tabla.
"""
        numero   estacion
        
        1        verano
        2        otoño
        3        invierno
        4        primavera

"""
# analisis: para la solucion de este problema, se requiere que el usuario ingrese un numero entero;
# luego que el sistema realice el proceso para devolver la estacion..
# Entrada: Numero(n) ; Estacion(e)

numero = int(input("Ingrese un numero entre 1 y 4:  "))

# OPCION 1
# if numero == 1:
#     print("verano")
# else:
#     if numero == 2:
#         print("otoño")
#     else:
#         if numero == 3:
#             print("invierno")
#         else:
#             if numero == 4:
            
#                 print("primavera")

#OPCION 2
 
match numero:
    
    case 1:
        print("verano")
        
    case 2:
        print("otoño")
        
    case 3:
        print("invierno")
        
    case 4:
        print("primavera")
        
    case _:
        print("numero invalido")


# OPCION 3

# if numero == 1:
#     print("verano")
# elif numero == 2:
#     print("otoño")
# elif numero == 3:
#     print("invierno")
# elif numero == 4:
#     print("primavera")
# else:
#     print("numero invalido")
