## dado un caracter determinar si es una vocal
## analisis: para la solucion de este problema, se requiere que el usuario ingrese un caracter, luego , 
## que el sistema verifique si es una vocal 

caracter = input("ingrese un caracter: ")

resultado = "no es una vocal"

# if caracter == "a" or caracter == "A" or caracter == "e" or caracter == "E" or caracter == "i" or caracter == "I" or caracter == "o" or caracter == "O" or caracter == "u" or caracter == "U":
#     print("el caracter es una vocal")
# else:
#     print("el caracter no es una vocal")



if caracter == "a" or caracter == "A":
    resultado = "el caracter es una vocal"
    
if caracter == "e" or caracter == "E":
    resultado = "el caracter es una vocal"
    
if caracter == "i" or caracter == "I":
    resultado = "el caracter es una vocal"
    
if caracter == "o" or caracter == "O":
    resultado = "el caracter es una vocal"
    
if caracter == "u" or caracter == "U":
    resultado = "el caracter es una vocal"

print("el resultado es: ", resultado)


# if caracter == "a":
#     print("el caracter es una vocal")
# elif caracter == "e":
#     print("el caracter es una vocal")
# elif caracter == "i":
#     print("el caracter es una vocal")
# elif caracter == "o":
#     print("el caracter es una vocal")
# elif caracter == "u":
#     print("el caracter es una vocal")
# else:
#     print("el caracter no es una vocal")    