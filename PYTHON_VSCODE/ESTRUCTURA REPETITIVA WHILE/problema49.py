## Enunciado: Dado un numero, devuelva el inverso del numero.
# Analisis: Para la solucion de este problema se requiere
# que el usuario ingrese el numero; luego, que el sistema
# procese y devuelva el inverso del numero.

"""
        Entrada:                         Salida:
        Numero(n)                       Numero inverso(i)

"""
n = int(input("Ingrese un numero: "))

i = 0

while(n>0):
        d = n % 10
        i = i * 10 + d
        n = n // 10
print(f"El inverso del numero es: {i}")
        
        