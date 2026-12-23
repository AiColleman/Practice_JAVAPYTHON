package Condicionales;

import java.util.Scanner;

public class propuesta27 {
    public static void main(String[] args){
        //# Enunciado: obtenga el nombre del estado civil segun la siguiente tabla.
        //"""
        //            codigo          Estado civil
        //            0               Soltero
        //            1               Casado
        //            2               Divorciado
        //            3               Viudo
        //"""

        int c;
        String e;
        Scanner teclado = new Scanner(System.in);
        System.out.println("Ingrese el codigo de 0 al 3: ");
        c = teclado.nextInt();

        switch (c){
            case 0:
                e = "Soltero";
                break;
            case 1:
                e = "Casado";
                break;
            case 2:
                e = "Divorciado";
                break;
            case 3:
                e = "Viudo";
                break;
            default:
                e = "CODIGO INCORRECTO";
        }
        System.out.println("El estado civil es: " + e);
    }
}
