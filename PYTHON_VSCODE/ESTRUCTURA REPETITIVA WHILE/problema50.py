# Enunciado: Crear un algoritmo que indique si un numero es cubo 
# perfecto (anstrong) o no, se dice que un numero es cubo perfecto
#si al sumar los cubos de sus digitos dan el mismo numero
# por ejemplo 153 cubos de sus digitos 1^3 + 5^3 + 3^3 = 153, 
# el numero 153 es cubo perfecto.

# Analisis: Para la solucion de este problema, se requiere que el 
# el usuario ingrese el numero y el sistema procesa y determina
# si es o no un cubo perfecto.

# Entrada: Numero(n)
# Salida: Respuesta(r);  -CUBO PERFECTO  -NO ES CUBO PERFECTO

n = int(input("Ingrese un numero: "))
s = 0
m = n

while (n>0):    
    d = n % 10
    s += d ** 3
    n = n // 10

if (s == m):
    print("ES CUBO PERFECTO")
else:
    print("NO ES CUBO PERFECTO")       

    