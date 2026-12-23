# Crear un programa que al ingresar 3 numeros enteros devuelva los numeros ordenados en 
# forma ascendente y en forma descendente.

a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el segundo numero: "))
c = int(input("Ingrese el tercer numero: "))

# MENOR
if a > b and a > c:
    mayor = a

else:
    if b > a and b > c:
        mayor = b
    else:
        mayor = c
        print(mayor)  

# MAYOR 
if a < b and a < c:
    menor = a
else:
    if b < a and b < c:
        menor = b
    else:
        menor = c
        print(menor)

intermedio = a + b + c - (mayor + menor)

print("ASCENDENTE: ", menor, intermedio, mayor)

print("DESCENDENTE: ", mayor, intermedio, menor)



# SOLUCION CASI CORRECTA
# if a < b and b < c:
#     if a < c:
#         print("Ascendente: ", a,b,c)
#     else:
#         print("Error")    

# else:
    
#     if a > b and b > c:
        
#         if a > c:
#             print("Descendente: ", a, b, c) 
    
#         else:
#             print("Error")
          
           