## dado un numero, devolver el doble si el numero no es par, caso contrario el triple.
## analisis: para la solucion de este problema, se requiere que el usuario ingrese un numero entero n;
##luego que el sistema verifique y devuelva el doble o el triple del numero.


n = int(input("ingrese un numero entero: "))

if n % 2 != 0:
    print("impar: ", n * 2)
    
else:
    print("par: ", n * 3)
    