#Enunciado : Obtener la cantidad de los primeros N numeros multiplos de 5.
# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un numero;
# luego, que el sistema realice el proceso para devolver la cantidad de numeros multiplos de 5.
# Entrada:                      Salida:
# Numero(n)                     Cantidad(c) 
n = int(input("Ingrese un numero: "))

c = 0
for i in range(1, n + 1,5): ## el 5 hace un incremente de 5 en 5
    c += 1

print(f"La cantidad de numeros multiplos de 5 son {c}")