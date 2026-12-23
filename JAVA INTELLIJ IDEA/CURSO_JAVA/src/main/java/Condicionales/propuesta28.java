package Condicionales;

import java.util.Scanner;

public class propuesta28 {
    public static void main(String[] args){
        //# Enunciado: Determinar el monto que recibira un trabajador por utilidades,
        // despues de ingresar el tiempo de servicio y el cargo. Segun la ste tabla:
        //"""
        //
        //    Tiempo de servicio      Administrador   Contador    Empleado
        //    entre 0 y 2 años        2000            1500        1000
        //    entre 3 y 5 años        2500            2000        1500
        //    entre 6 y 8 años        3000            2500        2000
        //    mayor a 8 años          4000            3500        1500
        //"""

        int m = 0;
        int t;
        String s;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el tiempo de servicio: ");
        t = teclado.nextInt();

        System.out.println("Ingrese su cargo: ");
        s = teclado.next().toLowerCase();

//        if (s == "administrador" || s == "a"){
//            if (t>= 0 && t <= 2){
//                m = 2000;
//            }
//        }
        switch (s){
            case "administrador", "a","A":
                if (t >=0 && t <=2){
                    m = 2000;
                    break;
                }else if(t>=3 && t<=5){
                    m = 2500;
                    break;
                }else if (t >= 6 && t <= 8){
                    m = 3000;
                    break;
                } else if (t>8){
                    m = 4000;
                    break;
                }else {
                    System.out.println("Valor incorrecto");
                    break;
                }
            case "contador","c","C":

                if (t >=0 && t <=2){
                    m = 1000;
                    break;
                }else if(t>=3 && t<=5){
                    m = 1500;
                    break;
                }else if (t >= 6 && t <= 8){
                    m = 2000;
                    break;
                } else if (t>8){
                    m = 3500;
                    break;
                }else {
                    System.out.println("Valor incorrecto");
                    break;
                }
            case "empleado","E","e":
                if (t >=0 && t <=2){
                    m = 1500;
                    break;
                }else if(t>=3 && t<=5){
                    m = 2000;
                    break;
                }else if (t >= 6 && t <= 8){
                    m = 2500;
                    break;
                } else if (t>8){
                    m = 1500;
                    break;
                }else {
                    System.out.println("Valor incorrecto");
                    break;
                }
            default:
                System.out.println("Trabajador incorrecto");
        }

        System.out.println("El monto es: " + m);
    }
}
