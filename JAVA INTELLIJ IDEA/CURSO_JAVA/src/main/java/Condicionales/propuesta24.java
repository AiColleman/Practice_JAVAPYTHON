package Condicionales;

import java.util.Scanner;

public class propuesta24 {
    public static void main (String[] args){

        // //# Enunciado: Dado el numero de un canal de television,
        //    //# determine cual es el nombre del canal.
        int c;
        String nc;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero del canal: ");
        c = teclado.nextInt();

        if (c == 1){
            nc = "America";
        }else{
            if (c == 2){
                nc = "Panamericana";
            }else{
                if (c == 3){
                    nc = "TV go";
                }else{
                    nc = "No existe canal";
                }
            }
        }
        System.out.println("El canal es: "+nc);

    }

}
