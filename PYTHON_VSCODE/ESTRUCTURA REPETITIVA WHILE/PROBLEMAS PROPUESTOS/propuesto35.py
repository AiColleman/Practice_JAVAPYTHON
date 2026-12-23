# Enunciado: Se requiere saber si existe un determinado digito en un numero dado.


n = int(input("Ingrese un numero: "))
d = int(input("Ingrese un digito: "))
m = n
while n > 0:
    b = n % 10
    
    if (b == d):
        
        print(f"El digito {d} esta en {m}")  
        break;
    else:
        print(f"El digito {d} no esta en {m}")  
        
        
    n //= 10
    
    

