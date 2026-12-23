# Enunciado: En una empresa se ha determinado la sgte.
# politica de descuento.
"""
    tarjeta         sexo
                hombres mujeres
    obrero       15 %   10%    
    empleado     20%    15%
"""
# Determine mediante un programa, cual sera el monto del 
# descuento al sueldo ingresado de un trabajador.

m = int(input("Ingrese el monto: "))

t = input("Que trabajador es (obrero(o)/empleado(e): ").lower()

s = input("Ingrese su sexo (m/f): ").lower()

if (t == "o"):
    if (s == "m"):
        d = m * 15/100
    else:
        if (s == "f"):
            d = m * 10/100
        else:
            print("Sexo no valido")
else:
    if (t == "e"):
        if (s == "m"):
            d = m * 20/100
        else:
            if (s == "f"):
                d = m * 15/100
            else:
                print("Sexo no valido")
    else:
        print("Tipo de trabajador no valido")
    
    
print (f"El descuento es: {d}")
