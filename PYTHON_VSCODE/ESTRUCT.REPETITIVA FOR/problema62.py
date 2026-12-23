#Enunciado: Crear el algoritmo que indique si un numero es perfecto o no.
# Se dice que un numero es perfecto cuando la suma de sus divisores es igual al numero.
# por ejemplo: 6 es un numero perfecto porque sus divisores son 1, 2 y 3 y su suma es igual a 6.
# si el numero es 9, sus divisores son 1 y 3 y su suma es igual a 4, por lo tanto
# no es un numero perfecto.
# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un numero;
# luego, que el sistema devuelva si el numero es perfecto o no.
# Entrada               # Salida
# Numero(n)            Respuesta(r) - Es perfecto o no

n = int(input("Ingrese un numero: "))
sd = 0
d = 1
cd = " "
ncd = " "
for i in range(1,n):
    if (n % i == 0):
        sd += i
        cd += str(i) + " "
    else:
        ncd += str(i) + " "
if (n == sd):
    print("El numero es perfecto")
    print(f"divisor: {cd}")    
else:
    print("El numero no es perfecto")
    print(f"No divisor: {ncd}")