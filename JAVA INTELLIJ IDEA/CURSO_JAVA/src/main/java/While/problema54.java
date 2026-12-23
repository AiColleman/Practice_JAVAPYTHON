package While;

import java.sql.SQLOutput;
import java.util.Scanner;

public class problema54 {
    public static void main(String[] args){
        //# Enunciado:  Dado un numero y su base, determine si el numero pertenece a la base
        //# ingresada. Recuerde que un numero pertenece a una base si sus digitos son
        //# menores a su base.
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese
        //# un numero; luego que el sistema verifique y determine si pertenece a la base.
        //
        //"""
        //        Entrada                         Salida
        //        Numero(n)                       Respuesta(r); -BASE CORRECTA  -BASE INCORRECTA
        //        Base(b)
        //"""

        int n;
        int b;
        int d = 0;
        String r = " ";
        boolean flag = true;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        System.out.println("Ingrese la base: ");
        b = teclado.nextInt();

        while(n > 0){
            d = n % 10;
            n /= 10;
            if (d >= b){
                flag = false;
                break;
            }
        }

        if (flag){
            r = " BASE CORRECTA";
        }else{
            r = "BASE INCORRECTA";
        }
        System.out.println(r);
    }
}
