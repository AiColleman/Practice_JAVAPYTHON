## debido a los excelentes resultados, el restaurante decide ampliar sus ofertas de acuerdo a
# la siguiente escala de consumo (ver tabla), determinar el monto del descuento, el importe del
# impuesto y el importe a pagar.

# analisis: para la solucion de este problema, se requiere que el usuario ingrese el consumo, luego
# que el sistema verifique y calcule el monto del descuento, el impuesto y el importe a pagar.

# entrada: C  ; salida: monto del descuento: m_d, impuesto: m_igv , importe a pagar: p


c = int(input("Ingrese el consumo: "))


# # codigo con mala logica:
    
# # # if c <= 100: 
# # #     m_d = 10/100 * c
# # # else: 
# # #     if c > 100:
# # #         m_d = 20/100 * c
# # #     else:
# # #         m_d = 30 /100 * c

# solucion 1:
    
# if c <= 100:
#     m_d = 10/100 * c
#     m_igv = (c- m_d) * 19/100
#     p =  c - m_d + m_igv
    
#     print("monto del descuento: ", m_d)
#     print("impuesto: ", m_igv)
#     print("importe a pagar: ", p)
# elif 100 < c < 200:

#     m_d =  20/100 * c
#     m_igv = (c- m_d) * 19/100
#     p =  c - m_d + m_igv
    
#     print("monto del descuento: ", m_d)
#     print("impuesto: ", m_igv)
#     print("importe a pagar: ", p)
# else:
#     m_d = 30/100 * c
#     m_igv = (c- m_d) * 19/100
#     p =  c - m_d + m_igv
#     print("monto del descuento: ", m_d)
#     print("impuesto: ", m_igv)
#     print("importe a pagar: ", p)



# solucion correcta no muy optima --- 2
# if 100 < c < 200:
#     m_d = 20/100 * c
#     print("desucuento 20: ", m_d)
    
# elif c > 200:
    
#     m_d = 30/100 * c
#     m_igv = (c- m_d) * 19/100
#     p =  c - m_d + m_igv
#     print("monto del descuento: ", m_d)
#     print("impuesto: ", m_igv)
#     print("importe a pagar: ", p)


# elif c <= 100:
#     m_d = 10/100 * c
#     print( "10%: ",m_d)
    

# solucion alternativa no optima -- 3
# if c > 200:
    
#     m_d = 30/100 * c
#     m_igv = (c- m_d) * 19/100
#     p =  c - m_d + m_igv
#     print("monto del descuento: ", m_d)
#     print("impuesto: ", m_igv)
#     print("importe a pagar: ", p)


    
# elif c > 100:
    
#     m_d = 20/100 * c
#     print("desucuento 20: ", m_d)

# elif c <= 100:
#     m_d = 10/100 * c
#     print( "10%: ",m_d)
    
    
if c > 200:
    m_d = 30/100 * c 
    m_igv = (c - m_d) * 19/100
    p = (c - m_d) + m_igv
    print("30 %: ", m_d)
    print("impuesto igv: ", m_igv)
    print("importe a pagar: ", p)

else:
    if c > 100:
        m_d = 20/100 * c
        m_igv = (c - m_d) * 19/100
        p = (c - m_d) + m_igv
        print("20 %: ", m_d)
        print("impuesto igv: ", m_igv)
        print("importe a pagar: ", p)

        
    
    else:
        m_d = 10/100 * c
        m_igv = (c - m_d) * 19/100
        p = (c - m_d) + m_igv
        print("10 %: ", m_d)
        print("impuesto igv: ", m_igv)
        print("importe a pagar: ", p)

        
        