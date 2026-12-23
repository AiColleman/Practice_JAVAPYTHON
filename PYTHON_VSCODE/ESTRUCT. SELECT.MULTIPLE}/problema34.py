# Enunciado: Determine el importe a pagar para el examen de admision de una 
# universidad, cuyo valor depende del nivel socioeconomico y el colegio
# de procedencia.
"""
 
                    colegio             nivel social
                                         | A | B| C|
                    nacional            300 | 200 |100 
                    particular          400 | 300 |200
"""

# Analisis: Para la solucion de este problema se requiere que el usuario ingrese,
# el colegio y el nivel socioeconomico; luego, que el sistema verifique y determine
# el monto a pagar.
# Entrada: Colegio (c), Nivel(n);  Salida : Monto a pagar(mp)


c = input("Ingrese el colegio: (nacional/particular) ")
n = input("Ingrese el nivel socioeconomico: a/b/c: ")

mp = 0
match c:
    case "nacional" | "n":
        if n == "a" or n == "A":
            mp = 300
        elif n == "b" or n == "B":
            mp = 200
        elif n == "c" or n == "C":
            mp = 100
        else:
            print("Nivel socioeconomico no valido")
    case "particular" | "p":
        if n == "a" or n == "A":
            mp = 400
        elif n == "b" or n == "B":
            mp = 300
        elif n == "c" or n == "C":
            mp = 200
        else:
            print("Nivel socioeconomico no valido")
    case _:
        print("Colegio no valido")
print("El monto a pagar es: ", mp)