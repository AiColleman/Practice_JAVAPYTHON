##Ejercicio 1
#SUM A + B
a = 5
b = 5
print(a+b)


#%%
##EJERCICIO 2
## SUM IN LOOP 

Entrada =  int(input("Ingrese la cantidad de numero: "))
suma= []
for i in range(1,Entrada):
    ##suma = int(i)
    suma.append(i)

    print(suma)
    print(sum(suma))
print(suma)    
print(type(suma))
    
    

# %%

E = input("Ingrese un numero: ")
if E.isdigit():
    print("Es un numero")
else:
    print("No es un numero")
    
# %%

l = range(5)
if l:
    print("La lista no esta vacia")
    
print(type(l))
# %%
import math

def imprimeLogaritmo(x):
    if x <= 0:
        print ("Solo numeros positivos, por favor.") 
        return 
    result = math.log(x) 
    print("El log de x es", result)
    
print(imprimeLogaritmo(4))
# %%


def dosNumeros(a, b):
    if a * b <= 1000:
        return a * b  # print(a*b)  return a * b
    else:
        return a + b

print(dosNumeros(20, 30)) 

# # Guardamos el resultado devuelto en una variable
resultado_operacion = dosNumeros(20, 30)

# # Ahora podemos seguir usando ese valor para otras cosas
resultado_final = resultado_operacion + 500
print(resultado_final) # Esto imprimiría 1100


# %%
# RECURSIVIDAD

def cuenta_atras(n):
    if n == 0:
        print("Despegando!")
    else:
        print(n)
        cuenta_atras(n-1)
        
cuenta_atras(5)
# %%

par = []
impar= []
while True:
    a= int(input("Ingrese un numero: "))
    if a % 2 == 0 & a <=10:
        # print(a)
        par.append(a)
        # print("el numero es par")
        print(par)
        
    else:
        # print(a)
        # print("el numero es impar")
        impar.append(a)
        print(impar)
        
# %%
