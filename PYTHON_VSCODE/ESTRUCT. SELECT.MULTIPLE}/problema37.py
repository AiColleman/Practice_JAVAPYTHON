# Enunciado: Diseñe un algoritmo que califique el puntaje obtenido en el lanzamiento
# de tres dados en base a la cantidad de seis obtenidos, de acuerdo a lo siguiente.

"""
Tres seis: oro
dos seis : plata
un seis : bronce
ningun seis :  perdio
"""
#Analisis: Para la solucion de este problema, se requiere que el usuario ingrese el puntaje 
# de los dados; luego, que el sistema verifique y determine el premio.

"""
Entrada:                                        Salida:                                         premio(9)
primer dado (d1)                                premio(p)
segundo dado(d2)
tercer dado(d3)

"""

d1 = int(input("Ingrese el primer dado: "))
d2 = int(input("Ingrese el segundo dado: "))
d3 = int(input("Ingrese el tercer dado: "))

if (d1 == 6 and d2 == 6 and d3 == 6):
    p = "oro"
elif (d1 == 6 and d2 == 6) or (d1 == 6 and d3 == 6) or (d2 == 6 and d3 == 6):
    p = "plata"
elif (d1 == 6 or d2 == 6 or d3 == 6):
    p = "bronce"
else:
    p = "perdio, NO CONSIGUIO NINGUN SEIS"
print(p)   
  