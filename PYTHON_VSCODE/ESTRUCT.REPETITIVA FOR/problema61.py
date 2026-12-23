# Hallar el cuadrado de un numero usando la siguiente relacion: n^2 = 1 + 3 + 5 + ... + (2n - 1)
# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un numero;
# luego, que el sistema devuelva el cuadrado del numero ingresado.
# Entrada               # Salida
# Numero(n)            Cuadrado(c)

n = int(input("Ingrese un numero: "))
c = 0
for i in range(1,n+1,1):
    c = c + (2*i - 1)
print(f"EL cuadrado del numero ingresado es: {c}")