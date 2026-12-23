package Condicionales;

import java.util.Scanner;
public class problema33 {
    public static void main(String[] args){
        //
//        # Enunciado: En una universidad se ha establecido los siguientes puntajes de ingreso
//        # para sus respectivas facultades.
//
//                """
//                                Facultad            puntaje minimo

//                                sistemas                100
//                                electronica             90
//                                industrial              80
//                                administracion          70
//                """
//        # De acuerdo al puntaje obtenido por un postulante, determinar la facultad a la
//        # cual ingreso o dar un mensaje correspondiente para el caso que no ingrese.
//
//        # Analisis: para la solucion de este problema se requiere que el usuario
//        # ingrese el puntaje; luego, que el sistema verifique y devuelva la facultad
//        # que ingreso.
//        #Entrada: Puntaje(p) ;      Salida: Facultad(f)

        int p;
        String f = " ";

        Scanner teclado = new Scanner(System.in);

        System.out.print("INGRESE EL PUNTAJE CORRESPONDIENTE: ");
        p = teclado.nextInt();


        if (p >= 100){
            f = "Ingreso a la facultad de sistemas";
        }else if(p >= 90 && p < 100){
            f = "Ingreso a la facultad de electronica";
        }else if (p >= 80 && p <90){
            f = "Ingreso a la facultad de industrial";
        }else if( p >= 70 && p < 80){
            f = "Ingreso a la facultad de administracion";
        }else{
            f = "Usted no alcazo a los puntajes";
        }
        System.out.println(f);

    }

}
