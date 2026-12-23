
# PRUEBA DE NUMEROS IMPARES USANDO EL CICLO WHILE
par = []
impar= []
c = 0

while c < 10:
    a= int(input("Ingrese un numero: "))
    if a % 2 == 0:
        # print(a)
        par.append(a)
        print("lista de pares")
        print(par)
        c= c+1
    else:
        # print(a)
        print("lista de impares")
        impar.append(a)
        print(impar)      
        c= c+1
    print(c)