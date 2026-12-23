package Condicionales;

import java.util.Scanner;

public class propuesta25 {
    public static void main(String[] args){
        //# Enunciado: En una empresa se ha determinado la sgte.
        //# politica de descuento.
        //"""
        //    tarjeta         sexo
        //                hombres mujeres
        //    obrero       15 %   10%
        //    empleado     20%    15%
        //"""
        //# Determine mediante un programa, cual sera el monto del
        //# descuento al sueldo ingresado de un trabajador.

        String t;
        String s;
        double d = 0;
        int m;
        Scanner teclado = new Scanner(System.in);
        System.out.println("Ingrese su monto: ");
        m = teclado.nextInt();

        System.out.println("Ingrese su rol/(obrero o empleado): ");
        t = teclado.next();

        System.out.println("Ingrese su sexo / M o F: ");
        s = teclado.next();
        switch (t) {
            case "obrero", "OBRERO", "O", "o":
                switch (s){
                    case "masculino","MASCULINO","M","m":
                        d = m * 15/100;
                        break;
                    case "FEMENINO", "femenino","F","f":
                        d = m * 10/100;
                        break;
                }
                break;
            case "EMPLEADO","empleado","E", "e":
                switch (s){
                    case "MASCULINO", "masculino","M","m":
                        d = m * 20/100;
                        break;
                    case "FEMENINO", "femenino", "F","f":
                        d = m*15/100;
                        break;
                }
                break;
//            default:
//                d = 0;
//                break;

        }
        System.out.println("El descuento es: "+d);

    }
}
