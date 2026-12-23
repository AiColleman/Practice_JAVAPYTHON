# Enunciado : Dado un numero entero de un digito (0 al 9), devolver el numero en letras.
# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un numero entero
# luego que el sistema verifique y devuelva el numero en letras.

# Entrada: Numero (n) ;  Salida : Resultado(r)

n = int(input("Ingree un numero del 0 al 9: "))

# Opcion 1

# if n == 0:
#     r = "cero"
# else:
#     if n==1:
#         r = "uno"
#     else:
#         if n==2:
#             r = "dos"
#         else:
#             if n == 3:
#                 r = "tres"
#             else:
#                 if n == 4:
#                     r = "cuatro"
#                 else:
#                     if n == 5:
#                         r = "cinco"
#                     else:
#                         if n == 6:
#                             r = "seis"
#                         else:
#                             if n == 7:
#                                 r = "siete"
#                             else:
#                                 if n == 8:
#                                     r = "ocho"
#                                 else:
#                                     if n == 9:
#                                         r = "nueve"
#                                     else:
#                                         r = "numero no encontrado"

# print(r)


# Opcion 2

# if n == 1:
#     r = "uno"
# elif n == 2:
#     r = "dos"
# elif n == 3:
#     r = "tres"
# elif n == 4:
#     r = "cuatro"
# elif n == 5:
#     r = "cinco"
# elif n == 6:
#     r = "seis"
# elif n == 7:
#     r = "siete"
# elif n == 8:
#     r = "ocho"
# elif n == 9:
#     r = "nueve"
# else:
#     r = "numero no encontrado"
# print(r)

# OPCION 3

match n:
    case 0:
        r = "cero"
    case 1:
        r = "uno"
    case 2:
        r = "dos"
    case 3:
        r = "tres"  
    case 4:
        r = "cuatro"
    case 5:
        r = "cinco"
    case 6:
        r = "seis"
    case 7:
        r = "siete"
    case 8:
            
        r = "ocho"
    case 9:
        r = "nueve"
    case _:
        r = "numero no encontrado"
print(r)