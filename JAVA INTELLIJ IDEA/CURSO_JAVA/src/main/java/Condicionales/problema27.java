package Condicionales;

import java.util.Scanner;
public class problema27 {


    public static void main (String[] args) {


        //Enunciado : Dado un numero entero de un digito (0 al 9), devolver el numero en letras.
        //Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un numero entero
        //luego que el sistema verifique y devuelva el numero en letras.
        //
        // Entrada: Numero (n) ;  Salida : Resultado(r)

        int n;

        String r = " ";

        System.out.println("Ingrese el numero de 0 al 9: ");
        Scanner teclado = new Scanner(System.in);
        n = teclado.nextInt();

        // OPCION 1

//        if (n==1){
//            r = "uno";
//        }else{
//            if (n == 2){
//                r = "dos";
//            } else{
//                if (n == 3){
//                    r = "tres";
//                }else{
//                    if (n == 4){
//                        r = "Cuatro";
//                    }else {
//                        if (n == 5){
//                            r = "cinco";
//                        }else{
//                            if (n == 6){
//                                r = "seis";
//                            }else{
//                                if (n == 7){
//                                    r = "siete";
//                                } else {
//                                    if (n == 8){
//                                        r = "ocho";
//                                    }else {
//                                        if (n == 9){
//                                            r = "nueve";
//                                        }else{
//                                            if (n == 0){
//                                                r = " cero";
//                                            } else{
//                                                r = "NUMERO NO ENCONTRADO";
//                                            }
//
//                                        }
//                                    }
//                                }
//                            }
//                        }
//                    }
//                }
//            }
//        }
//
//        System.out.println(r);

        // OPCION 2

//        if (n == 0){
//            r = "cero";
//        } else if (n == 1){
//            r = "uno";
//        }else if (n == 2){
//            r = "dos";
//        }else if (n == 3){
//            r = "tres";
//        }else if (n == 4){
//            r = "Cuatro";
//        }else if (n == 5){
//            r = "Cinco";
//        }else if (n == 6){
//            r = "seis";
//        }else if (n == 7){
//            r = "siete";
//        }else if (n == 8){
//            r = "ocho";
//        }else if (n == 9){
//            r = "nueve";
//        }else{
//            r = "NUMERO NO ENCONTRADO";
//        }
//        System.out.println(r);







        // OPCION 3
        switch (n){
            case 0:
                r = "cero";
                break;
            case 1:
                r = "uno";
                break;
            case 2:
                r = "dos";
                break;
            case 3:
                r  = "tres";
                break;
            case 4:
                r = "cuatro";
                break;
            case 5:
                r = "cinco";
                break;
            case 6:
                r = "seis";
                break;
            case 7:
                r = "siete";
                break;
            case 8:
                r = "ocho";
                break;
            case 9:
                r = "nueve";
                break;
            default:
                r = "NUMERO NO ENCONTRADO";
        }
        System.out.println(r);
    }


}
