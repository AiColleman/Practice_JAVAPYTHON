## dados 3 numeros, devolver los numeros en orden ascendente

## analisis: para la solucion del problema se necesita que el usuario ingrese 3 numeros, 
##luego que el sistema verifique y devuelva los numeros ordenados en forma ascendente.
## primero se debe encontrar el numero mayor, luego el numero menor y al final el numero intermedio.
## el cual resulta de sumar los tres numeros para despues restarle (mayor + menor)

numero1 = int(input("ingrese el primer numero: "))
numero2 = int(input("ingrese el segundo numero: "))
numero3 = int(input("ingrese el tercer numero: "))

# a = [numero1, numero2, numero3]
# maxi = max(a)
# mini = min(a)
# intermedio = sum(a) - maxi - mini

# print("los numeros en orden ascendente son: ", mini, intermedio, maxi)


if numero1 > numero2 and numero1 > numero3:
    print("el numero mayor es: ", numero1)
elif numero2 > numero1 and numero2 > numero3:
    print("el numero mayor es: ", numero2)
else:
    print("el numero mayor es: ", numero3)
    
    

    
if numero1 < numero2 and numero1 < numero3:
    print("el numero menor es: ", numero1)
elif numero2 < numero1 and numero2 < numero3:
    print("el numero menor es: ", numero2)
else:
    print("el numero menor es: ", numero3)
    
intermedio = numero1 + numero2 + numero3 - (max(numero1, numero2, numero3) + min(numero1, numero2, numero3))
print("el numero intermedio es: ", intermedio)
