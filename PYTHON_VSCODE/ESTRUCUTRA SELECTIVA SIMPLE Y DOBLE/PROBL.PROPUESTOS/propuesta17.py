# Enunciado: Dados los siguientes datos de entrada: saldo anterior, tipo de movimiento r(retiro) o d (deposito)
# y monto de transaccion, obtener como dato de salida el saldo actual.

sa = int(input("saldo anterior: "))
tm = input("tipo de movimiento retiro(r) o deposito(d): ")
mt = int(input("monto de transaccion: "))

if tm == "r" or tm == "retiro":
    sa = sa - mt
    
else:
    sa = sa + mt
    
print("saldo actual: ", sa)