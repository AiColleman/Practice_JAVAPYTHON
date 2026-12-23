# CREAR UN PROGRAMA QUE PERMITA CONVERTIR UNA CANTIDAD DE SEGUNDOS EN HORAS, MINUTOS Y SEGUNDOS.

ts= int(input("Ingrese el tiempo expresado en segundos: "))

h = 3600
m = 60 


hora = ts//h
ts = ts % h
minuto = ts //m
segundo = ts % m    

print("La hora es la siguiente: ", hora)

print("El minuto es el siguiente: ", minuto)

print("El segundo es el siguiente: ", segundo) 