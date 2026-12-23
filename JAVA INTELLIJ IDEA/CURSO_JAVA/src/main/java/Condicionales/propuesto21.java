package Condicionales;

import java.util.Scanner;

public class propuesto21 {
    public static void main(String[] args){
        // Enunciado: Dado el numero de un mes, devolver el mes en letras.

        int m;
        String r;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero de un mes: ");
        m = teclado.nextInt();
        switch (m){
            case 1:
                r = "Enero";
                break;
            case 2:
                r = "Febrero";
                break;
            case 3:
                r = "Marzo";
                break;
            case 4:
                r = "Abril";
                break;
            case 5:
                r = "Mayo";
                break;
            case 6:
                r = "Junio";
                break;
            case 7:
                r = "Julio";
                break;
            case 8:
                r = "Agosto";
                break;
            case 9:
                r = "Septiembre";
                break;
            case 10:
                r = "Octubre";
                break;
            case 11:
                r = "Noviembre";
                break;
            case 12:
                r = "Diciembre";
                break;
            default:
                r = "EL MES ES INCORRECTO";
        }
        System.out.println(r);
    }
}
