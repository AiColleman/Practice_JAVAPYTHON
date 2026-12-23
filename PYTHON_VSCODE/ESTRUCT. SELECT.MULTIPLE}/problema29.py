# for i in range(5):
#     print(i)
#     for j in range(11):
#         print(i , " x " , j , "= " , i * j)

# Enunciado: Dada una letra, determinar si es una vocal.
#Analisis: para la solucion de este problema se requiere que el usuario ingrese una letra "l",
# luego que el sistema analice y determine si es una vocal.
"""
Entrada: Letra(l)
Salida: Resultado(r)
"""

l = input("Ingrese una letra: ")

match l:
    case "a" | "A":
        r = " a es una vocal"
        
        
    case "e"| "E":
        r = "e es una vocal"
    case "i"| "I":
        r = "i es una vocal"
    case "o"| "O":
        r = "o es una vocal"
    case "u"|"U":
        r = "u es una vocal"
    case _:
        r = "No es una vocal"
print(r)