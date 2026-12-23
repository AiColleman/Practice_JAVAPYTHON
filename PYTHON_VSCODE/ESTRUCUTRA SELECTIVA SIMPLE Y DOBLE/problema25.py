# Enunciado: Dado la hora, minuto y segundo, encuentre la hora del siguiente segundo.

# Analisis: para la solucion de este problema se requiere que el usuario ingrese la
# hora, minuto y segundo; luego que el sistema verifique y determine la hora, minuto 
#  y segundo del siguiente segundo.
#  Entrada: hora (h), minuto (m) y segundo (s)
# Salida: hora (h), minuto (m) y segundo (s) 


h = int(input("ingrese la hora: "))
m = int(input("Ingrese el minuto: "))
s = int(input("Ingrese el segundo: "))


# El codigo perfecto puesto que funciona de 0 a 23 horas y de 0 a 59 minutos y segundos.
    

if m == 59 and s == 59 and h <=23:
    h +=1
    m = 0
    s = 0
    print("el siguiente segundo es: ", h, ":", m, ":", s)
else:
    if (h >= 24 and m >= 60 and s >= 60) or h >24:
        
        print("la hora, minuto y segundo ingresados no son validos")
    else:
        h = h
        m = m
        s = s
        print("el siguiente segundo es: ", h, ":", m, ":", s)
        
 
 
 
 
 ## CODIGO NO MUY EFICIENTE   
# s += 1  
# if s == 60:
#     s = 0
    
#     m += 1
#     if m == 60:
#         m = 0
#         h += 1
#         print("el siguiente segundo es: ", h, ":", m, ":", s)
#         if h == 24:
#             h = 0
#             print("el siguiente segundo es: ", h, ":", m, ":", s)

# else:
#     print("numeros no validos")




