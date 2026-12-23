package Condicionales;

import java.util.Scanner;
public class Estacion {

    public static void main (String[] args){
        //variables
        int n;
        String estacion = "";
        Scanner teclado = new Scanner(System.in);

        System.out.print("Ingrese el numero de 1 al 4: ");
        n = teclado.nextInt();

//        if (n == 1){
//            estacion = "verano";
//        }else{
//            if (n == 2){
//                estacion = "otoño";
//            } else {
//                if (n == 3){
//                    estacion = "invierno";
//                } else {
//                    if (n == 4){
//                        estacion = "primavera";
//                    } else{
//                        estacion = "El numero es invalido";
//                    }
//                }
//            }
//        }
//
//        System.out.println("LA ESTACION ES: " + estacion);

// OPCION 2
//        switch (n){
//            case 1:
//                estacion = "verano";
//                break;
//            case 2:
//                estacion = "otoño";
//                break;
//            case 3:
//                estacion = "invierno";
//                break;
//            case 4:
//                estacion = "primavera";
//                break;
//            default:
//                estacion =  "Numero invalido";
//                break;
//
//
//        }
//
//        System.out.println(estacion);


        // OPCION 3

        if (n==1){
            estacion = "Verano";
        } else if (n == 2){
            estacion = "Otoño";
        } else if (n == 3){
            estacion = "Invierno";
        } else if(n == 4){
            estacion = "Primavera";
        } else{
            estacion = " Numero invalido";
        }

        System.out.println(estacion);
    }
}

