## determinar si un numero es positivo, negativo o neutro
## analisis: para la solucion de este problema, se requiere que el usuario ingrese un numero, luego ,
## que el sistema verifique si es positivo, negativo o neutro

# r = ""
numero = int(input("ingrese un numero: "))

# if numero > 0:
#     r = "el numero que insertaste es positivo"

# if numero < 0:
#     r =  "el numero que insertaste es negativo"

# if numero == 0:
#     r =  "el numero que insertaste es neutro"

# print("resultado", r)


if numero > 0:
    print("el numero que insertaste es positivo")
elif numero < 0:
    print("el numero que insertaste es negativo")
elif numero == 0:
    print("el numero que insertaste es neutro")  
else:
    print("fin")