#Enunciado:  Una empresa ha establecido diferentes precios para sus productos,
# segun la calidad.

"""
                                calidad
                    producto    1     2         3                 
                        1   5000    4500      4000
                        2   4500    4000      3500
                        3   4000    3500      3000                
"""
# Cree un programa que devuelva el precio a pagar por un producto y una calidad dada.
#Analisis: para la solucion de este problema, se requiere que el usuario ingrese la
# calidad y el producto, luego el sistema verifica y determina el precio.
# Entrada: Calidad(c), Producto(p) ;        Salida: Precio(precio)

c = int(input("Ingrese la calidad: "))
p = int(input("Ingrese el producto: "))

# OPCION 1

# match p:
#     case 1:
#         if c == 1:
#             precio = 5000
#         elif c == 2:
#             precio = 4500
#         elif c == 3:
#             precio = 4000
#         else:
#             precio = "Calidad no valida"
#     case 2:
#         if c == 1:
#             precio = 4500
#         elif c == 2:
#             precio = 4000
#         elif c == 3:
#             precio = 3500
#         else:
#             precio = "Calidad no valida"   
#     case 3:
#         if c == 1:
#             precio = 4000
#         elif c == 2:
#             precio = 3500
#         elif c == 3:
#             precio = 3000
#         else:
#             precio = "Calidad no valida"
#     case _:
#         precio = "Producto no valido"
# print(precio)     

# OPCION 2  
        
match p:
    case 1:
        match c:
            case 1:
                precio = 5000
            case 2:
                precio = 4500
            case 3:
                precio = 4000
            case _:
                precio = "Calidad no valida"
    case 2:
        match c:
            case 1:
                precio = 4500
            case 2:
                precio = 4000
            case 3:
                precio = 3500
            case _:
                precio = "Calidad no valida"
    case 3:
        match c:
            case 1:
                precio = 4000
            case 2:
                precio = 3500
            case 3:
                precio = 3000
            case _:
                precio = "Calidad no valida"
    case _:
        precio = "Producto no valido"
print(precio)           
           
