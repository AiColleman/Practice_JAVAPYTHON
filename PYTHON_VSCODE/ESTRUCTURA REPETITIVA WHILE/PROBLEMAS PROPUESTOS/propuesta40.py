# Enunciado: Dados dos numeros, obtener el MCD (maximo comun divisor), utilice el metodo de 
# factorizacion simultanea
# recuerde, el maximo comun divisor es el divisor mayor comun de todos ellos.

n1 = int(input("Ingrese el primer numero: "))
n2 = int(input("Ingrese el segundo numero: "))

mcd = 1
p = 2  ## 1 no porque no da resultado

while( p <= n1 and p <= n2):
    if(n1 % p == 0 and n2 % p == 0):
        n1 = n1 // p
        n2 = n2 // p
        mcd = mcd * p
    
    else:
        p += 1

print(f"El maximo comun divisor es: {mcd} ")        

