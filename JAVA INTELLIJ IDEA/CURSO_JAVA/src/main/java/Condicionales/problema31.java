package Condicionales;

import java.util.Scanner;

public class problema31 {
    public static void main(String[] args){
        //
//        # Enunciado: Dado la nota promedio de un alumno, obtener la categoria
//        # segun la siguiente tabla.
//
//                """
//                        promedio        categoria
//                        entre 0 y 5      pesimo
//                        entre 6 y 10     malo
//                        entre 11 y 14     regular
//                        entre 15 y 17     bueno
//                        entre 18 y 20     excelente
//                """
//        # Analisis: para la solucion de este problema se requiere que el usuario ingrese el promedio, luego,
//        # que el sistema verifique y devuelva categoria.
//
//        # ENTRADA: promedio(p);         SALIDA: Categoria(c)

        int p;
        String c = " ";

        Scanner teclado = new Scanner(System.in);

        System.out.print("Ingrese el promedio: ");
        p = teclado.nextInt();

        //OPCION 1

//        if(p >= 0 && p <= 5){
//            c = "El promedio es pesimo";
//        }else if (p >= 6 && p <= 10){
//            c = "El promedio es malo";
//        }else if (p >= 11 && p <= 14){
//            c = "El promedio es regular";
//        }else if( p>=15 && p<=17){
//            c = "El promedio es bueno";
//        }else if (p>= 18 && p<=20){
//            c = "El promedio es excelente";
//        }else{
//            c = " INGRESE EL PROMEDIO CORRECTO";
//        }
//
//        System.out.println(c);

        //OPCION 2

        switch (p){
            case 0:
            case 1:
            case 2:
            case 3:
            case 4:
            case 5:
                c = "El promedio es pesimo";
                break;
            case 6:
            case 7:
            case 8:
            case 9:
            case 10:
                c = "El promedio es malo";
                break;
            case 11:
            case 12:
            case 13:
            case 14:
                c = "El promedio es regular";
                break;
            case 15:
            case 16:
            case 17:
                c = "El promedio es bueno";
                break;
            case 18:
            case 19:
            case 20:
                c = "El promedio es excelente";
                break;
            default:
                c = "INGRESE EL PROMEDIO CORRECTO";
        }
        System.out.println(c);
    }

}
