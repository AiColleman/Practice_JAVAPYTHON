## determinar si un numero es par o impar
## analisis: para la solucion de este problema, se requiere que el usuario ingrese un numero entero n;
##luego que el sistema verifique si el numero es par o impar.

n = int(input("ingrese un numero entero: "))

if n % 2 == 0:
    print("el numero es par")
else:
    print("el numero es impar")