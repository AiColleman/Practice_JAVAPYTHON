#Enunciado: Dado dos numeros, diga si son amigos o no. recuerde que dos numeros son amigos 
# cuando la suma de los divisores del primer numero es igual al segundo numero y la suma de
# los divisores del segundo numero es igual al primer numero.
# Ejemplo: divisores de 220 son: 1 +2 +4 +5 +10 +11 +20 +22 +44 +55 +110 = 284
# divisores de 284 son: 1 +2 +4 +71 +142 = 220
# Analisis: Para la solucion de este problema se requiere que el usuario ingrese dos numeros;
# luego, que el sistema devuelva si los numeros son amigos o no.
# Entrada               # Salida
# Numero1(n1)          Respuesta(r) - Son amigos o no
# Numero2(n2)

n1 = int(input("Ingrese el primer numero: "))
n2 = int(input("Ingrese el segundo numero: "))
sd1 = 0
sd2 = 0


for i in range(1, n1+1//2):
    if(n1 % i == 0):
        sd1 += i
        print(f"n1: {i} ")

for i in range(1, n2+1//2):
    if (n2 % i == 0):
        sd2 += i;
        print(f"n2: {i}")
if(sd1 == n2 and sd2 == n1):
    print("Los numeros son amigos")
else:
    print("Los numeros no son amigos")                