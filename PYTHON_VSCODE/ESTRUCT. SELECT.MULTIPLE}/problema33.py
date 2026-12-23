# Enunciado: En una universidad se ha establecido los siguientes puntajes de ingreso
# para sus respectivas facultades.

"""
                Facultad            puntaje minimo
                sistemas                100
                electronica             90
                industrial              80
                administracion          70
"""
# De acuerdo al puntaje obtenido por un postulante, determinar la facultad a la 
# cual ingreso o dar un mensaje correspondiente para el caso que no ingrese.

# Analisis: para la solucion de este problema se requiere que el usuario
# ingrese el puntaje; luego, que el sistema verifique y devuelva la facultad
# que ingreso.
#Entrada: Puntaje(p) ;      Salida: Facultad(f)

p = int(input("Ingrese el puntaje: "))

if p >= 100:
    f = "Sistemas"
else:
    if p >= 90 and p < 100:
        
        f = "Electronica"
    else:
        if p >= 80 and p < 90:
            f = "Industrial"
        else:
            if p >= 70 and p < 80:
                f = "Administracion"
            else:
                f = "No ingreso"
print(f)                