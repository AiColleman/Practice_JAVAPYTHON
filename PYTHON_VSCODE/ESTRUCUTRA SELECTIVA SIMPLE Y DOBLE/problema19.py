## un restaurante ofrece un descuento dle 10% para consumos de hasta s/. 100 y un descuento de 20% 
## para consumos mayores. para ambos casos se aplica un impuesto del 19 %. determinar el monto del
# descuento, impuesto y el importe a pagar

## analisis: para la solucion de este problema se requiere que el usuario ingrese el consumo, luego
# que el sistema verifique y calcule el monto del descuento, el impuesto y el importe a pagar.

consumo = int(input("ingrese el consumo: "))

if consumo <= 100:
    m_d = 10/100 * consumo
    m_igv = (consumo - m_d) * 19/100
    p = consumo - m_d + m_igv
    print("Se realiza un descuento de 10 %: ", m_d)
else:
    
    m_d = 20/100 * consumo
    m_igv = (consumo - m_d) * 19/100
    p = consumo - m_d + m_igv
    print("Se realizo un descuento de 20 %: ", m_d)

print("Monto de descuento ",m_d)
print("impuesto IGV: ",m_igv)
print("importe a pagar: ", p)