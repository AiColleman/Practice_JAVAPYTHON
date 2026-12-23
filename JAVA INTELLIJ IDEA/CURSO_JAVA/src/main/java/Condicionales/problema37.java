package Condicionales;

import java.util.Scanner;

public class problema37 {
    public static void main(String[] args){
        //# Enunciado: Diseñe un algoritmo que califique el puntaje obtenido en el lanzamiento
        //# de tres dados en base a la cantidad de seis obtenidos, de acuerdo a lo siguiente.
        //
        //"""
        //Tres seis: oro
        //dos seis : plata
        //un seis : bronce
        //ningun seis :  perdio
        //"""
        //#Analisis: Para la solucion de este problema, se requiere que el usuario ingrese el puntaje
        //# de los dados; luego, que el sistema verifique y determine el premio.
        //
        //"""
        //Entrada:                                        Salida:
        //primer dado (d1)                                premio(p)
        //segundo dado(d2)
        //tercer dado(d3)
        //
        //"""

        int d1, d2, d3;
        String p;

        Scanner teclado = new Scanner(System.in);

        System.out.print("Ingrese el primer dado: ");
        d1 = teclado.nextInt();

        System.out.print("Ingrese el segundo dado: ");
        d2 = teclado.nextInt();

        System.out.print("Ingrese el tercer dado: ");
        d3 = teclado.nextInt();

        if (d1 == 6 && d2 == 6 && d3==6){
            p = "Oro";
        } else if ((d1 == 6 && d2 == 6) || (d1 == 6 && d3 == 6) || (d2 == 6 && d3 == 6)){
            p = "Plata";
        }else if (d1 == 6 || d2 == 6 || d3 == 6){
            p = "Bronce";
        }else{
            p = "Perdio, no saco ningun 6";
        }
        System.out.println(p);


    }
}
