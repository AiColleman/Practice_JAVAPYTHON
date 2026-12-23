package While;

import java.util.Scanner;

public class problema53 {
    public static void main(String[] args){
        //# Enunciado: Dado un numero, determine si es un numero primo, recuerde que un numero primo es
        //# aquel que solo es divisible por 1 y por si mismo.
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un numero;
        //# luego, que el sistema determine si es primo.
        //
        //"""
        //            Entrada                 Salida
        //            Numero(n)               Respuesta(r); -ES PRIMO ; -NO ES PRIMO
        //"""

        int n;
        int i;
        boolean flag = true;
        String r;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        i = 2;
        while (i <= n/2){
            if(n % i == 0){
                flag = false;
                break;
            }
            i++;
        }
        if (flag){
            r = "Es primo";
        }else{
            r = "No es primo";
        }

        System.out.println(r);
    }
}
