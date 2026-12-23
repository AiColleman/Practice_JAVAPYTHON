package Condicionales;

import java.util.Scanner;

public class problema39 {
    public static void main(String[] args){
        //# Enunciado: Dado una fecha valida, halle la fecha del siguiente dia.
        //# Analisis: para la solucion de este problema, se requiere que el usuario ingrese
        //# el dia, mes y año; luego, que el sistema devuelva la fecha del sgte dia.
        //"""
        //Entrada:                    Salida:
        //dia (d)                      dia (d)
        //mes (m)                      mes (m)
        //año (a)                      año (a)
        //"""

        int d;
        int m;
        int a;
        int dmax;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el dia: ");
        d = teclado.nextInt();

        System.out.println("Ingrese el mes: ");
        m = teclado.nextInt();

        System.out.println("Ingrese el año: ");
        a = teclado.nextInt();

        switch (m){
            case 1, 3,5,7,8,10,12:
                dmax = 31;
                break;
            case 4,6,9,11:
                dmax = 30;
                break;
            case 2:
                if (a%4 == 0 && (a%100 !=0 || a%400 == 0)){
                    dmax = 29;
                }else{
                    dmax = 28;
                }
            default:
                dmax = 0;
                break;
        }

        d = d + 1;

        if (d >= dmax){
            d = 1;
            m = m + 1;
            if (m == 13){
                m = 1;
                a = a + 1;
            }
        }

        System.out.println(d);
        System.out.println(m);
        System.out.println(a);
    }
}
