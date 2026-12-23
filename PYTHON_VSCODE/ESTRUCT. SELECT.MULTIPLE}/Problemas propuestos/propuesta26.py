# una fruteria ofrece las manzanas con descuento, segun la 
# siguiente tabla:
"""
            kilos       %descuento
            0 - 2        0%
            2.01 - 5     10%
            5.01 - 10    20%
            mayor a 10    30%
"""
# Determinar cuanto pagara una persona que compre
# manzanas en esa fruteria.

# Solución
kilos = float(input("¿Cuántos kilos de manzanas desea comprar? "))
precio_por_kilo = float(input("¿Cuál es el precio por kilo? "))

# Determinar el descuento según los kilos
if kilos <= 2:
    descuento = 0
elif kilos <= 5:
    descuento = 10
elif kilos <= 10:
    descuento = 20
else:
    descuento = 30

# Calcular el total a pagar
total = kilos * precio_por_kilo
descuento_cantidad = total * (descuento / 100)
total_final = total - descuento_cantidad

# Mostrar resultados
print(f"\n--- Factura de Compra ---")
print(f"Kilos comprados: {kilos} kg")
print(f"Precio por kilo: ${precio_por_kilo:.2f}")
print(f"Subtotal: ${total:.2f}")
print(f"Descuento aplicado: {descuento}% (${descuento_cantidad:.2f})")
print(f"Total a pagar: ${total_final:.2f}")

