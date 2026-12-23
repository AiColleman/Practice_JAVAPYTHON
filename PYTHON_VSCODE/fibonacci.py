# def fibo(a):
#     # a =  int(input("Ingrese el rango de valores: "))
#     for i in range(a):
#         if i == 0:
#             print(0)
#         elif i == 1:
#             print(1)
#         else:
#             print(fibo(i-1) + fibo(i-2))
            
            
            
# fibo(10)
# Sucesión de Fibonacci usando un ciclo for
n = 10  # Cantidad de números a mostrar
a = 0
b = 1

# for i in range(10):
#         if i == 0:
#             print(0)
#         elif i == 1:
#             print(1)
#         else:
#             print(i(i-1) + i(i-2))


# Sucesión de Fibonacci usando un ciclo for
n = 10  # Cantidad de números a mostrar
a = 0
b = 1

print("Sucesión de Fibonacci:")
for i in range(n):
    print(a)
    # Guardamos el valor de 'a' en el siguiente paso
    suma = a + b
    a = b
    b = suma
    
    
    
    ### FIBONACCI CON WHILE
a = 0
b = 1
c = 0
while  c < 30:
    print(a) 
    
    c +=1
    
    suma = a + b
    a = b
    b = suma