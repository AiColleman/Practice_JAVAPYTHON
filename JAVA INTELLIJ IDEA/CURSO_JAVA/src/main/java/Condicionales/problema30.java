package Condicionales;

import java.util.Scanner;

public class problema30 {
    public static void main(String[] args){


//        # Enunciado: Al ingresar el numero de un mes, devolver la estacion del año
//        de acuerdo a la siguiente tabla.
//
//               mes      estacion
//
//                1,2,3       verano
//                4,5,6      otoño
//                7,8,9      invierno
//                10,11,12    primavera
//

//         Analisis: para la solucion de este problema se requiere que el usuario ingrese el numero del mes; luego
//#          que el sistema verifique y determine la estacion..
//
//#          Entrada: Mes(m) ;  Salida: Condicionales.Estacion(e)

        int m;
        String e = " ";
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero del mes: ");
        m = teclado.nextInt();

        // OPCION 1

//        if (m == 1 || m == 2 || m == 3){
//            e = "La estacion es verano";
//        }else if (m == 4 || m == 5 || m ==6){
//            e = "La estacion es otoño";
//        }else if(m == 7 || m == 8 || m == 9){
//            e = "La estacion es invierno";
//        }else if (m == 10 || m == 11 || m == 12){
//            e = "La estacion es primavera";
//        }else{
//            e = " El mes es invalido";
//        }
//
//        System.out.println(e);

        // OPCION 2

        switch (m){
            case 1 ,2, 3:  // la coma es para multiples opciones
                e = "La estacion es verano";
                break;
            case 4, 5 ,6:
                e = "La estacion es otoño";
                break;
            case 7,8,9:
                e = "La estacion es invierno";
                break;
            case 10,11,12:
                e = "La estacion es primavera";
                break;
            default:
                e = "El numero del mes es invalido";
                break;
        }

        System.out.println(e);
    }
}
