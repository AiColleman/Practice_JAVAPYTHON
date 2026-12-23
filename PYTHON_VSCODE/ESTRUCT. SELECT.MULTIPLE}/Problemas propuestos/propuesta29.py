# Enunciado: Segun la sgte tabla, obtener la ciudad que visitara, despues de ingresar
# su sexo y el puntaje obtenido en un examen:
"""

            puntaje             Masculino   Femenino   
            entre 18 y 35       Arequipa     cuzco
            entre 36 y 75       Cuzco         Iquitos
            mayor a 75           Iquitos       Arequipa
"""

s = input("Ingrese su sexo (m/f): ").lower()
p = int(input("Ingrese su puntaje: "))

c = " NOTHING "
if (s == "m"):
    if (p>= 18 and p <= 35):
        c = "Arequipa"
    elif ( p>= 36 and p <=75):
        c = "Cuzco"
    elif (p > 75):
        
        c = "Iquitos"
    else: 
        print("EL PUNTAJE m ES INCORRECTO")
elif ( s == "f"):
    if (p>= 18 and p <= 35):
        c = "Cuzco"
    elif ( p>= 36 and p <=75):
        c = "Iquitos"
    elif (p > 75):
        
        c = "Arequipa"
    else: 
        print("EL PUNTAJE f ES INCORRECTO")
else:
    print("El sexo es invalido")        
    
print(f"La ciudad destino es {c}")    