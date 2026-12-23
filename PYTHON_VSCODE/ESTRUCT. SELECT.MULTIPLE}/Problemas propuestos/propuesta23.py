# Enunciado: Dados los siguientes operadores  aritmeticos (+,-,*,/)
# devuelva el nombre del operador

op = input("Ingrese el operador: ")

if op == "+":
    print("Suma")
else:
    if op == "-":
        print("Resta")
    else:
        if op == "*":
            print("Multiplicacion")
        else:
            if op == "/":
                print("Division")
            else:
                print("El Operador no es valido")
print("Fin del programa")