# Enunciado: Dada una fecha determine cuantos dias faltan para que se acabe el año.

d = int(input("Ingrese el dia: "))
m = int(input("Ingrese el mes: "))
y = int(input("Ingrese el año: "))

# match m:
#     case 1:
#         d = 31 - d
#     case 2:
#         if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0):
#             d = 29 - d
#         else:
#             d = 28 - d
#     case 3:
#         d = 31 - d
#     case 4:
#         d = 30 - d
#     case 5:
#         d = 31 - d
#     case 6:
#         d = 30 - d
#     case 7:
#         d = 31 - d
#     case 8:
#         d = 31 - d
#     case 9:
#         d = 30 - d
#     case 10:
#         d = 31 - d
#     case 11:
#         d = 30 - d
#     case 12:
#         d = 31 - d
#     case _:
#         print("mes invalido")
# print(f"Faltan {d} dias para el mes")            

match(m):
    case 1|3|5|7|8|10|12:
        dmax = 31 
    case 2:
        if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0):
            dmax = 29
        else:
            dmax = 28
    case 4|6|9|11:
        dmax = 30  
    case _:
        print("mes invalido")
        
df = dmax - d        

for i in range(m+1, 13):
    match(i):
        case 1|3|5|7|8|10|12:
            df += 31
        case 2:
            if y % 4 == 0 and (y % 100 != 0 or y % 400 == 0):
                df += 29
            else:
                df += 28
        case 4|6|9|11:
            df += 30  
        case _:
            print("mes invalido")   
            
print(f"Faltan {df} dias para acabar el año")    