## determinar si un numero es multiplo de 3 y 5
## analisis: para la solucion de este problema, se requiere que el usuario ingrese un numero entero n; 
##luego que el sistema analice y determine si el numero es multiplo de 3 y 5.

a = int(input("ingrese un  numero entero: "))

if a % 3 == 0 and a % 5 ==0:
    print("el numero es multiplo de 3 y 5")
else:
    print("el numero no es multiplo de 3 y 5")