# enunciado: un negocio tiene dos tipos de cliente: cliente general (G) y cliente afiliado (A).
# acepta dos formas de pago; al contado (C) y en plazos (P). Nos piden crear un programa que al 
# ingresar el monto de la compra se obtenga el monto del descuento o el monto del recargo y el 
# total a pagar, segun la siguiente tabla.

# tipo ---               contado (c) --- plazos (p)
#                         descuento        recargo 
         
# cliente general (g)        15%              10%
# cliente afiliado (a)       20%              5%

# Analisi: para la solucion de este problema se requiere que el usuario ingrese el Monto 
# de la compra, el tipo de cliente y la forma de pago;  luego que el sistema verifique 
# y determine el monto de descuento o recargo, y el total a pagar.

# entrada: monto de la compra (mc); tipo de cliente (tc); forma de pago (fp)
# salida: monto de descuento o recargo (m); total a pagar (tp)

mc = int(input("Ingrese el monto de la compra: "))
tc = input("que tipo de cliente es? (General (g) o afiliado (a)): ")
fp = input("Escriba la forma de pago,  contado (c) o Plazos (p) ")

# Segun la forma de pago

# if fp == "c" or fp == "contado":
#     if tc == "g" or tc == "general": #cliente general
#         m = 15/100 * mc
#         tp = mc - m
#         print("monto de descuento: ", m)
#         print("El total a pagar: ",tp)
#     else:
#         m = 20/100 * mc # cliente afiliado
#         tp = mc - m
#         print("monto de descuento: ",m)
#         print("El total a pagar: ", tp)
# else:
    
#     if tc == "g" or tc == "general": #cliente general
#         m = 10/100 * mc
#         tp = mc - m
#         print("monto de recargo: ",m)
#         print("El total a pagar: ", tp)
#     else:
#         m = 5/100 * mc #cliente afiliado
#         tp = mc - m
#         print("monto de recargo: ",m)
#         print("El total a pagar: ", tp) 
         
         
# Segun el tipo de cliente 

# if tc == "g" or tc == "general":
#     if fp == "c" or fp == "contado":
#         m = 15/100 * mc
#         tp = mc - m
#         print("El monto de descuento es: ", m)
#         print("Total a pagar: ", tp)
#     else:
#         m = 10/100 * mc
#         tp = mc - m
#         print("El monto de recargo es: ", m)
#         print("Total a pagar: ", tp)
# else:
#     if fp == "c" or fp == "contado":
#         m = 20/100 * mc
#         tp = mc - m
#         print("El monto de descuento: ",m)
#         print("Total a pagar: ", tp)
#     else:
#         m = 5/100 * mc
#         tp = mc - m
#         print("El monto de recargo es: ", m)
#         print("Total a pagar: ", tp)
        
        
        
if tc == "g" and fp == "c":
    m = 15/100 * mc
    tp = mc - m
    print("El monto de descuento es: ", m)
    print("Total a pagar: ", tp)
elif tc == "g" and fp == "p":
    m = 10/100 * mc
    tp = mc - m
    print("El monto de recargo es: ", m)
    print("Total a pagar: ", tp)
elif tc == "a" and fp == "c":
    m = 20/100 * mc
    tp = mc - m
    print("El monto de descuento: ",m)
    print("Total a pagar: ", tp)
else:
    m = 5/100 * mc
    tp = mc - m
    print("El monto de recargo es: ", m)
    print("Total a pagar: ", tp)
