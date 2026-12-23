#  Enunciado: Dado un numero, devolver el digito mayor
# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un
# numero entero; luego que el sistema verifique y devuelva el digito mayor.

# Entrada: Numero(n)
# Salida: Digito mayor(m)

n = int(input("INGRESE UN NUMERO ENTERO: "))
m = 0

while (n > 0):
    u = n % 10
    if (u > m):
        m = u
    n = n // 10
print(f"El digito mayor es: {m}")