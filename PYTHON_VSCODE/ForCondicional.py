# PRUEBA DE LOS NUMEROS PARES E IMPARES CON EL USO DE LOS CICLOS FOR 

a = int(input("Ingrese el rango de numeros: "))
par = []
impar = []
for i in range(a):
    if i % 2 == 0:
        
        par.append(i)
        # print(par)
    else:
        
        impar.append(i)
        # print(impar)
print("la lista de los numeros pares ", par)
print("la lista de los numeros impares ", impar)    
