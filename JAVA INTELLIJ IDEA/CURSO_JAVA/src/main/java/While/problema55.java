package While;

import java.util.Scanner;

public class problema55 {
    public static void main(String[] args){
        //# Enunciado: Dado un numero entero en base 10, convertir el numero a otra base
        //# menor que 10.
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese el numero
        //# entero y la base a convertir; luego, que el sistema devuelva el numero convertido a
        //# su nueva base.
        //
        //"""
        //            Entrada                         Salida
        //            Numero(n)                       Numero convertido(r)
        //            Base(b
        //"""

        int n;
        int b;
        int r = 0;
        int i = 0;
        int d;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero base 10 entero: ");
        n = teclado.nextInt();

        System.out.println("Ingrese la base a convertir: ");
        b = teclado.nextInt();

        while(n>0){ // conversion al reves
            d = n % b;
            n /= b;
            i = i * 10 + d;

        }
        while(i > 0){ // invierte el resultado anterior
            d = i % 10;
            i /= 10;
            r = r * 10 + d;
        }

        System.out.println("Numero convertido: " + r);
    }
}
