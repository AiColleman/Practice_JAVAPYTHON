package Condicionales;

import java.util.Scanner;

public class propuesta26 {
    public static void main(String[] args){
        //# una fruteria ofrece las manzanas con descuento, segun la
        //# siguiente tabla:
        //"""
        //            kilos       %descuento
        //            0 - 2        0%
        //            2.01 - 5     10%
        //            5.01 - 10    20%
        //            mayor a 10    30%
        //"""
        //# Determinar cuanto pagara una persona que compre
        //# manzanas en esa fruteria.

        double k;
        double d = 0;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el kilo de manzanas: ");
        k = teclado.nextDouble();

        double pk = 5;

        if (k >=0 && k<=2){
            d = pk * 0;

        }else if(k >2 && k <= 5){
            d = pk *10/100;
        }else if (k > 5 && k<=10){
            d = pk * 20/100;
        }else if(k > 10){
            d = pk * 30/100;
        }
        System.out.println("DESCUENTO" + d);





    }
}
