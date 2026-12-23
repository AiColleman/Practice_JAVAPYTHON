# Enunciado: Dado un nummero, determinar cual es el porcentaje de numeros pares, impares,
# y neutros(0) de los digitos

n = int(input("Ingrese un numero: "))
a = 0
p = 0
i = 0
ne = 0
while n > 0:
    
    d = n % 10    
    a += 1  
    if (d == 0):
        ne += 1
    elif (d % 2 == 0):
        p += 1
    else:
        i += 1
    n //= 10

pp = p / a * 100
pi = i / a * 100
pn = ne / a * 100

print(f"El porcentaje de numeros pares es {pp} %")
print(f"El porcentaje de numeros impares es {pi} %")
print(f"El porcentaje de numeros neutros es {pn} %")
print(f" El total de digitos es {a}")
    