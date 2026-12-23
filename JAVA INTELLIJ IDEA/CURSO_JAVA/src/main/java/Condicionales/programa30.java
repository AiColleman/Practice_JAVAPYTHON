package Condicionales;

import java.util.Scanner;

public class programa30 {
    public static void main(String[] args) {
        //# Enunciado: Dada una fecha determine cuantos
        // dias faltan para que se acabe el año.


        int m;
        int a;
        int d;
        int dmax = 0;
        int df = 0;
        Scanner teclado = new Scanner(System.in);
        System.out.println("Ingrese el dia: ");
        d = teclado.nextInt();

        System.out.println("Ingrese el mes: ");
        m = teclado.nextInt();

        System.out.println("Ingrese el año: ");
        a = teclado.nextInt();

        switch (m) {
            case 1, 3, 5, 7, 8, 10, 12:
                dmax = 31;
                break;
            case 4, 6, 9, 11:
                dmax = 30;
                break;
            case 2:
                if (a % 4 == 0 && (a % 100 != 0 || a % 400 == 0)) {
                    dmax = 29;
                    break;
                } else {
                    dmax = 28;
                    break;
                }
        }
//        if (d < dmax){
//            df = dmax - d;
//
//        }
        df = dmax - d;
        // Sumar días de los meses restantes
        for (int mes = m +1; mes <= 12; mes++) {
            if (mes == 1 || mes == 3 || mes == 5 || mes == 7 || mes == 8 || mes == 10 || mes == 12) {
                df += 31;
            } else if (mes == 4 || mes == 6 || mes == 9 || mes == 11) {
                df += 30;
            } else if (mes == 2) {
                if (a % 4 == 0 && (a % 100 != 0 || a % 400 == 0)) {
                    df += 29;
                } else {
                    df += 28;
                }
            }
        }

        System.out.println("Los dias faltantes son: " + df);



    }

}
