package Condicionales;

import java.util.Scanner;

public class problema38 {
    public static void main(String[] args){
        //# Enunciado: Dado el dia, mes y año, determine si es una fecha correcta,
        //# considere los años bisiestos.
        //# Analisis: Para la solucion de este problema se requiere que el usuario
        //# ingrese el dia, mes y año; luego que el sistema verifique y determine si el
        //# el resultado es o no una fecha correcta.
        //"""
        //Entrada:                                 Salida:
        //Dia (d)                                 Respuesta (r)
        //Mes (m)
        //Año (a)
        //"""

        int d = 0, m, a = 0, dmax = 0;
        String r;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el dia: ");
        d = teclado.nextInt();

        System.out.println("Ingrese el mes: ");
        m = teclado.nextInt();

        System.out.println("Ingrese el año: ");
        a = teclado.nextInt();

        switch (m){
            case 1,3,5,7,8,10,12:
                dmax = 31;
                break;
            case 4,6,9,11:
                dmax = 30;
                break;
            case 2:
                if (a % 4 == 0 && (a % 100 != 0 || a % 400 ==0)){
                    dmax = 29;
                    break;
                }else{
                    dmax = 28;
                    break;
                }
//            default:
//                dmax = 0;
//                break;


        }

        if ((d>0 && d <= dmax) && (m > 0 && m<13) && a>0){
            r = "correcto";

        }else{
            r = "Incorrecto";
        }

        System.out.println(r);
    }
}
