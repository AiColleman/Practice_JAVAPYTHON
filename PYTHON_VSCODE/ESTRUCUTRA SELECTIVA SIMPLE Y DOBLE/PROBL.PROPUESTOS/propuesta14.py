# Dado un numero entero, devolver el doble del numero si el numero es positivo, el 
# triple del numero si es negativo; y cero si el numero es neutro.
 

numero = int(input("Ingrese un numero entero n: "))

if numero == 0:
        numero = 0
        print("Numero neutro", numero)

    
else:
    if numero % 2 == 0:
        
        numero = numero * 2
        
        print("El doble del numero: ", numero)
    
    else:
        
        numero = numero * 3
        print("El triple del numero: ", numero)