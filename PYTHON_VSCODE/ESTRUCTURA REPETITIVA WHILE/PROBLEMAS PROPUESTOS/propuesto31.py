# Enunciado: Obtener el factorial de un numero, recuerde que el factorial de un numero es el
# producto de 1*2*3*...*n

n = int(input("Ingrese un numero: "))
c = 1
f = 1

while(c <= n):
    f = f * c
    c += 1

print(f"El factorial de {n}! es {f}")    