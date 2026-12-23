## Al ingresar el valor de una temperatura, obtener el tipo de clima segun la siguiente tabla.
# temp < 10 -- frio
# temp. entre 10 y 20 --- nublado
# temp. entre 21 y 30 --- calor
# temp. > 30 --- tropical

# Analisis: para la solucion de este problema se requiere que el usuario ingrese la temperatura, luego,
# que el sistema verifique y determine el clima

# entrada: temperatura(t) ; salida: clima (c)

t = int(input("Ingrese la temperatura: "))

# if t < 10:
#     print("El clima es frio")
# elif 10 <= t <= 20:
#     print("El clima esta nublado")
# elif 21 <= t <= 30:
#     print("El clima esta caluroso")
# else:
#     print("El clima es tropical")
    
if t < 10:
    print("clima: frio")
else:
    if t >= 10 and t <= 20:
        print("Clima: nublado")
    else:
        if t >= 21 and t <= 30:
            print("Clima: calor")
        else:
            print("clima:  tropical")