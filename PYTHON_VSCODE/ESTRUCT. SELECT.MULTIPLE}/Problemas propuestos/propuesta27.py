# Enunciado: obtenga el nombre del estado civil segun la siguiente tabla.
"""
            codigo          Estado civil
            0               Soltero
            1               Casado
            2               Divorciado
            3               Viudo
"""

c = int(input("Ingrese el codigo: "))

match c:
    case 0:
        print("Soltero")
    case 1:
        print("Casado")
    case 2:
        print("Divorciado")
    case 3:
        print("Viudo")
    case _:
        print("Codigo no valido")
print("Fin del programa")
