a = int(input("ingrese el primer numero: "))
b = int(input("ingrese el segundo numero: "))




cociente = a / b

modulo = a % b

pregunta = input("Que operacion desea realizar (cociente o modulo): ")

while True: 
    
    
    if pregunta.lower() == "cociente":
        
        print("El cociente es: ", cociente)
        
        
        break
    
    elif pregunta.lower() == "modulo":
        
        print("El modulo es: ", modulo)
        
        break

    else:
        
        pregunta = input("Que operacion desea realizar (cociente o modulo): ")
        
        
