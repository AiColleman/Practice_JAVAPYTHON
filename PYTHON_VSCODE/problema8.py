# CALCULAR EL INTERES COMPUESTO GENERADO POR UN CAPITAL DEPOSITADO DURANTE CIERTA CANTIDAD DE TIEMPO,
# A UNA TASA DE INTERES ANUAL DETERMINADA. APLIQUE LAS SIGUIENTES FORMULAS:
# M = (1+r%)**t*c   y  I = M - C

c = int(input("ingrese su capital: "))
r = int(input("ingrese la tasa de interes: "))
t = int(input("ingrese el tiempo: "))

M = ((1 + r/100)**t)*c


I = M - c

print("El interes ganado: ", I)
print("El monto producido: ", M)

















#%%


# numeros = [1, 2, 3, 4, 5]
# numeros.reverse()
# print(numeros)  # Resultado: [5, 4, 3, 2, 1]

# print(type(numeros))  # Resultado: <class 'list'>   

# print(dir(numeros))  # Muestra los métodos disponibles para la lista
# %%
