## dado 3 numeros enteros, devolver el numero mayor
## analisis: para la solucion de este problema, se requiere que el usuario ingrese 3 numeros enteros a, b y c;
##luego que el sistema analice y determine cual de los 3 numeros es el mayor.

a = int(input("ingrese el primer numero entero: "))
b = int(input("ingrese el segundo numero entero: "))
c = int(input("ingrese el tercer numero entero: "))


if a > b and a > c:
    print("el numero mayor es: ", a)     
elif b > a and b > c:
        print("el numero mayor es: ", b)   
elif c > a and c > b:
    print("el numero mayor es: ", c)
else:
    print("fin")
    