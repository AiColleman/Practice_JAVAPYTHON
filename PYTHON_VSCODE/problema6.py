#Dado un numero de 5 digitos, devolver en orden inverso

n = int(input("Ingrese un numero de 5 digitos: "))

ni = 0
ne = 0
# for i in range(1,5): 
#     print(i)
#     ni = n % 10
#     ne = n // 10
#     ni = ne % 10

ni = n % 10
ne = n // 10
a = ni * 10
print("1: ",ni)

ni = ne % 10
ne = ne // 10
a = (a + ni) * 10
print("2: ",ni)

ni = ne % 10
ne = ne // 10
a = (a + ni) * 10
print("3: ",ni)

ni = ne % 10
ne = ne // 10
a = (a + ni) * 10
print("4: ",ni)

# ni = ne % 10
# ne = ne // 10
# a = (a + ni) * 10
# print("5: ",ni)


a = a + ne
print("finalizadoo: ",a)
# print("total",ni)

# print("fuera",ni)   

# print("fuera",ne)   