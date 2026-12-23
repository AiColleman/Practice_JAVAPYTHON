package Condicionales;

import java.util.Scanner;

public class propuesto22 {
    public static void main(String[] args){
        // Enunciado: Lea un numero del 1 al 7 y devuelva el dia de la semana,
        // considere que 1 es domingo.
        int n;
        String ds;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero de 1 al 7: ");
        n = teclado.nextInt();

        switch (n){
            case 1:
                ds = "Domingo";
                break;
            case 2:
                ds = "Lunes";
                break;
            case 3:
                ds = "Martes";
                break;
            case 4:
                ds = "Miercoles";
                break;
            case 5:
                ds = "Jueves";
                break;
            case 6:
                ds = "Viernes";
                break;
            case 7:
                ds = "Sabado";
                break;
            default:
                ds = "NUMERO EQUIVOCADO00";
        }
        System.out.println("El dia de la semana es: "+ds);
    }
}
