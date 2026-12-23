# Despues de ingresar 4 notas, obtener el promedio de las 3 mejores. mostrar el mensaje
# "aprobado" , si el promedio es mayor o igual a 11;  caso contrario, mostrar "desaprobado"

nota1 = int(input("Ingrese la primera nota: "))
nota2 = int(input("Ingrese la segunda nota: "))
nota3 = int(input("Ingrese la tercera nota: "))
nota4 = int(input("Ingrese la cuarta nota: "))

# Mayor
if nota1 > nota2 and nota1 > nota3 and nota1 > nota4:
    ma = nota1
    

else:
    if nota2 > nota1 and nota2 > nota3 and nota2 > nota4:
        ma = nota2
    else:
        if nota3 > nota1 and nota3 > nota2 and nota3 > nota4:
            ma = nota3
        else:
            ma = nota4

print("Las mejores notas son: ", ma)

# menor

if nota1 < nota2 and nota1 < nota3 and nota1 < nota4:
    me = nota1
else:
    if nota2 < nota1 and nota2 < nota3 and nota2 < nota4:
        me = nota2
    else:
        if nota3 < nota1 and nota3 < nota2 and nota3 < nota4:
            me = nota3
        else:
            me = nota4

print("Las peores notas son: ", me)


intermedios = nota1 + nota2 + nota3 + nota4 - ma - me


promedio =  (ma + intermedios)/3

if promedio >= 11:
    print("El promedio es: ", promedio)
    print("Aprobado")
else:
    print("El promedio es: ", promedio)
    print("Desaprobado")

