# Enunciado: Determinar el monto que recibira un trabajador por utilidades, despues
# de ingresar el tiempo de servicio y el cargo. Segun la sguiente tabla:
"""

    Tiempo de servicio      Administrador   Contador    Empleado
    entre 0 y 2 años        2000            1500        1000
    entre 3 y 5 años        2500            2000        1500
    entre 6 y 8 años        3000            2500        2000
    mayor a 8 años          4000            3500        1500
"""
c = input("Ingrese el cargo: ").lower()
s = int(input("Ingrese el tiempo de servicio: "))

if (c == "administrador" or "A" or "a"):
    if (s>= 0 and s <= 2):
        m = 2000
    else:
        if (s>=3 and s <= 5):
            m = 2500
        else:
            if (s>=6 and s <= 8):
                m = 3000
            else:
                if (s>8):
                    m = 4000
                else:
                    print("Tiempo de servicio no valido")
else:
    if (c == "contador" or "C" or "c"):
        if (s>= 0 and s <= 2):
            m = 1500
        else:
            if (s>=3 and s <= 5):
                m = 2000
            else:
                if (s>=6 and s <= 8):
                    m = 2500
                else:
                    if (s>8):
                        m = 3500
                    else:
                        print("Tiempo de servicio no valido")   
    else:
        if (c == "empleado" or "E" or "e"):
            if (s>= 0 and s <= 2):
                m = 1000
            else:
                if (s>=3 and s <= 5):
                    m = 1500
                else:
                    if (s>=6 and s <= 8):
                        m = 2000
                    else:
                        if (s>8):
                            m = 1500
                        else:
                            print("Tiempo de servicio no valido")
        else:
            print("Cargo no valido")

print(f"El monto a recibir es: {m}")