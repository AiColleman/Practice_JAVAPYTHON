# Enunciado: Dados dos numeros, obtener el MCD (maximo comun divisor), utilice el metodo de 
# Euclides (divisiones sucesivas).

n1 = int(input("Ingrese el primer numero: "))
n2 = int(input("Ingrese el segundo numero: "))
a = n1
b = n2

while(b != 0):
    c = a % b
    a = b
    b = c
    
print(f"El MCD de {n1} y {n2} es {a}")