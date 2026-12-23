# Enunciado: Dado un rango de numeros determine cuantos numeros primos contiene.

n1 = int(input("Ingrese el primer valor: "))
n2 = int(input("Ingrese el ultimo valor: "))

i = n1 + 1;


primo = 0
noprimo = 0 
cp = " "
ncp = " "

while(i < n2):
    
    if (i == 1):
        noprimo += 1
        ncp += str(i) + " "
        
    else:
        p = 2
        esprimo = True
        
        while(p < i):
            if (i % p == 0):
                esprimo = False
                break
            p += 1 
            
        if (esprimo):
            primo += 1
            cp += str(i) + " "
        else:
            noprimo += 1
            ncp += str(i) + " "  
            
            
    
    i += 1

print(f"La cantidad de numeros primos es {primo}")
print(f"La cantidad de numeros no primos es {noprimo}")
print(f"Los numeros primos son {cp}")
print(f"Los numeros no primos son {ncp}")        
            