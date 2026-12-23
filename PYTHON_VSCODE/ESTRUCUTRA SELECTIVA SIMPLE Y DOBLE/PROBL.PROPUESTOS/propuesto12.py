# Dado dos numeros enteros, devolver el numero menor

numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el segundo numero: "))

if numero1 > numero2:
    menor = numero2
    print("El numero menor es: ", menor)

else:
    menor = numero1
    print("El numero menor es: ", menor)
