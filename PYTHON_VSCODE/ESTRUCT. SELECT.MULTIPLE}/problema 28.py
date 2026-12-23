# Enunciado: Dados dos numeros enteros y un operador (+, -,*,/), devolver
# la operacion de los dos numeros segun el operador ingresado. Considere que si
# el segundo numero es cero y el operador es "/", no es divisible con el primer
# numero, entonces devolver como resultado 0.

# Analisis: para la solucion de este problema se requiere que el usuario
# ingrese un operador y dos numeros. luego, que el sistema verifique la operacion
# que debe realizar y devuelva el resultado de la operacion.

"""
Entrada: Operador(op) , Numero (n1 y n2)
Salida: Resultado(r)
"""
n1 = int(input("Ingrese el primer numero: "))
n2 = int(input("Ingrese el segundo numero: "))

op = input("Diga el operador: ")

# if op == "+":
#     r = n1 + n2
# else:
#     if op == "-":
#         r = n1 - n2
#     else:
#         if op == "*":
#             r = n1 * n2
#         else:
#             if op == "/":
#                 if n2 == 0:
#                     r = 0
#                 else:
#                     r = n1 / n2
#             else:
#                 r = "Operador no valido"
# print(r)


## OPCION 2

match op:
    case "+":
        r = n1 + n2
    case "-":
        r = n1 - n2
    case "*":
        r = n1 * n2
    case "/":
        if n2 == 0:
            r = 0
        else:
            r = n1 / n2
    case _:
        r = "Operador no valido"
print("El resultado es: ", r)

    