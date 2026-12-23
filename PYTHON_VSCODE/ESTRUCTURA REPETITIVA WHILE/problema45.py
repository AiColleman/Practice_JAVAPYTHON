# Enunciado: Dado un numero, determinar cuantos digitos tiene.

# Analisis:  para la solucion de este problema se requiere que el usuario ingrese un 
# numero entero; luego que el sistema verifique y determine la cantidad de digitos
# que contiene.

# Entrada: Numero(n);       Salida: Cantidad de digitos(c)

n = int(input("Ingrese un numero: "))
c = 0

while (n > 0):
    n = n // 10
    c += 1
print(f"La cantidad de digitos es: {c}")