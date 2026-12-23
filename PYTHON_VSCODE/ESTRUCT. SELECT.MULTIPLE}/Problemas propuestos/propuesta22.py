# Enunciado: Lea un numero del 1 al 7 y devuelva el dia de la semana, considere
# que 1 es domingo.

n = int(input("Ingrese el numero de 1 al 7:"))

if (n == 1):
    print("Domingo")
else:
    if (n == 2):
        print("Lunes")
    else:
        if (n == 3):
            print("Martes")
        else:
            if (n == 4):
                print("Miercoles")
            else:
                if (n == 5):
                    print("Jueves")
                else:
                    if (n == 6):
                        print("Viernes")
                    else:
                        if (n == 7):
                            print("Sabado")
                        else:
                            print("Numero no valido")
print("Fin del programa")