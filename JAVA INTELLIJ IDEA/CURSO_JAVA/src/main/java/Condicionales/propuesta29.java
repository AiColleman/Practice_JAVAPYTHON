package Condicionales;

import java.util.Scanner;

public class propuesta29 {
    public static void main(String[] args){
        //# Enunciado: Segun la sgte tabla, obtener la ciudad que visitara,
        // despues de ingresar su sexo y el puntaje obtenido en un examen:
        //"""
        //
        //            puntaje             Masculino   Femenino
        //            entre 18 y 35       Arequipa     cuzco
        //            entre 36 y 75       Cuzco         Iquitos
        //            mayor a 75           Iquitos       Arequipa
        //"""

        String c = " ";
        int p;
        String s;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese su sexo: ");
        s = teclado.next().toLowerCase();

        System.out.println("Ingrese su puntaje obtenido: ");
        p = teclado.nextInt();

        switch(s){
            case "masculino","m":
                if (p >= 18 && p <= 35){
                    c = "Arequipa";
                    break;
                }else if(p > 35 && p < 76){
                    c = "Cuzco";
                    break;
                }else if(p > 75){
                    c = "Iquitos";
                    break;
                }else{
                    System.out.println("El puntaje no es valido");
                    break;
                }
            case "femenino","f":
                if (p >= 18 && p <= 35){
                    c = "Cuzco";
                    break;
                }else if(p > 35 && p < 76){
                    c = "Iquitos";
                    break;
                }else if(p > 75){
                    c = "Arequipa";
                    break;
                }else{
                    System.out.println("El puntaje no es valido");
                    break;
                }
            default:
                System.out.println("El sexo no es valido");
                break;

        }
        System.out.println("Ciudad destino es: " + c);
    }
}
