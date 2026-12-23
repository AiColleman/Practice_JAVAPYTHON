# Dado dos numeros enteros a y b, determinar cual es mayor con respecto al otro.

""" 
a  es mayor que b
b es mayor que a
a es igual a b

"""

a = int(input("Ingrese el primer numero: "))
b = int(input("Ingrese el segundo numero: "))


if a == b:
    print("los numeros ", a ,"y" , b , " son iguales")
else:
    if a > b:
        print("El numero ", a , "es mayor que " ,b)
    else:
        print("El numero ", b , " es mayor que ", a)