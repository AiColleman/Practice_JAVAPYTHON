package Condicionales;

import java.util.Scanner;
public class problema32 {
    public static void main(String[] args){
        //
//        # Enunciado: Al ingresar el dia y el numero de un mes, devolver la estacion del año
//        # de acuerdo a la siguiente tabla.
//                """
//                            Condicionales.Estacion        Tiempo
//                            verano          del 21 de diciembre al 20 de marzo
//                            otoño           del 21 de marzo al 21 de junio -- 6
//                            invierno        del 22 de junio al 22 de septiembre
//                            primavera       del 23 de septiembre al 20 de diciembre
//                """
//
//        # Analisis: para la solucion de este problema, se requiere que el usuario ingrese el dia
//        # y el mes; luego que el sistema verifique y devuelva la estacion.
//
//        # Entrada: Dia(d), Mes(m);      Salida: Condicionales.Estacion(e)

        int m ;
        int d;
        String e = " ";
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el dia: ");
        d = teclado.nextInt();


        System.out.println("Ingrese el numero de un mes: ");
        m = teclado.nextInt();

        if (m == 1){
            if (d >= 1 && d <= 31){
                e = "La estacion es verano";
            }else{
                e = "El dia es incorrecto";
            }

        }else if(m==2){
            if (d >= 1 && d <= 28){
                e = "La estacion es verano";
            }else{
                e = "El dia es incorrecto";
            }

        }else if(m==3){
            if (d >=1 && d<=20){
                e = "La estacion es verano";
            } else if (d >= 21 && d<= 31 ){
                e = "La estacion es otoño";
            }else{
                e = "El dia es incorrecto";
            }

        }else if (m==4){
            if (d >= 1 && d<= 30){
                e = "La estacion es otoño";

            }else{
                e = "El dia es incorrecto";
            }

        }else if(m==5){
            if (d >=1 && d <= 31){
                e = "La estacion es otoño";
            }else{
                e = "El dia es incorrecto";
            }

        }else if (m==6){
            if (d >= 1 && d<= 21){
                e = "La estacion es otoño";
            }else if (d > 21 && d < 30){
                e = "La estacion es invierno";
            }else{
                e= "El dia es incorrecto";
            }

        }else if(m == 7){
            if (d >= 1 && d<=31){
                e = "La estacion es invierno";
            }else{
                e = "El dia es incorrecto";
            }

        }else if (m == 8){
            if (d>=1 && d<=31){
                e = "La estacion es invierno";
            }else{
                e = "El dia es incorrecto";
            }

        }else if (m==9){
            if (d >= 1 && d <=22){
                e = "La estacion es invierno";
            }else if(d >= 23 && d <= 30 ){
                e = "La estacion es primavera";
            }else{
                e = "El dia es incorrecto";
            }

        }else if (m == 10){
            if (d>=1 && d<=31){
                e = "La estacion es primavera";
            }else{
                e = "El dia es incorrecto";
            }

        }else if (m== 11){
            if (d>=1 && d<=30){
                e = "La estacion es primavera";
            }else{
                e = "El dia es incorrecto";
            }

        }else if (m==12){
            if (d >= 1 && d <=20){
                e = "La estacion es primavera";
            }else if (d >= 21 && d <= 30){

                e = "La estacion es verano";
            }else{
                e = "El dia es incorrecto" ;
            }


        }else {

            e ="NUMERO INVALIDO";
        }
        System.out.println(e);



        //OPCION 2 ; pero no muy precisa como la primera

//        switch (m) {
//            case 1:
//            case 2:
//            case 3:
//                e = "La estacion es verano";
//                if (m == 3 && d >20){
//                    e = "La estacion es otoño";
//                }
//                break;
//            case 4:
//            case 5:
//            case 6:
//                e = "La estacion es otoño";
//                if (m == 6 && d > 21){
//                    e = "La estacion es invierno";
//                }
//                break;
//            case 7:
//            case 8:
//            case 9:
//                e = "La estacion es invierno";
//                if (m == 9 && d >22){
//                    e = "La estacion es primavera";
//                }
//                break;
//            case 10:
//            case 11:
//            case 12:
//                e = "La estacion es primavera";
//                if (m == 12 && d > 20){
//                    e = "La estacion es verano";
//                }
//                break;
//            default:
//                e = "El numero del mes es  invalido";
//                break;
//        }
//        System.out.print(e);

    }
}
