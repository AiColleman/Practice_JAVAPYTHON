package Condicionales;

import java.util.Scanner;

public class problema35 {
    public static void main(String[] args){
        //## Enunciado: Dado el numero del mes y el año (cuatro digitos) de una fecha
        //# determinar en letras que mes es y cuantos dias tiene. Considerar que
        //# febrero tiene 28 o 29 dias si el año es bisiesto, un año es bisiesto si es
        //# multiplo de 4, pero no de 100 y si de 400.
        //
        //#Analisis: Para la solucion de este problema, se requiere que el usuario ingrese el
        //# mes y el año; luego , que el sistema verifique y determine cuantos dias tiene y
        //# el nombre del mes.
        //
        //# Entrada: Mes(m), Año(a) ;           Salida: Dias(d), Mes letras (ml)
        String ml = " ";
        int m,a,d = 0;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el mes: ");
        m = teclado.nextInt();

        System.out.println("Ingrese el año: ");
        a = teclado.nextInt();

        switch (m) {
            case 1:
                ml = "El mes es enero";
                d = 30;
                break;
            case 2:
                if (a % 4 == 0 && (a % 100 != 0 || a % 400 == 0)) {
                    d = 29;
                } else {
                    d = 28;
                }
                ml = "El mes es Febrero";
                break;
            case 3:
                d = 30;
                ml = "El mes es marzo";
                break;
            case 4:
                d = 31;
                ml = "El mes es abril";
                break;
            case 5:
                d = 28;
                ml = "El mes es mayo";
                break;
            case 6:
                d = 30;
                ml = "El mes es junio";
                break;
            case 7:
                d = 30;
                ml = "El mes es julio";
                break;
            case 8:
                d = 30;
                ml = "El mes es agosto";
                break;
            case 9:
                d = 30;
                ml = "El mes es septiembre";
                break;
            case 10:
                d = 30;
                ml = "El mes es octubre";
                break;
            case 11:
                d = 30;
                ml = "El mes es noviembre";
                break;
            case 12:
                d = 31;
                ml = "El mes es diciembre";
                break;
        }

        System.out.println(d);
        System.out.println(ml);


    }
}
