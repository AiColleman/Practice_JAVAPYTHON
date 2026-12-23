package While;

import java.util.Scanner;

public class problema49 {
    public static void main(String[] args){
        //## Enunciado: Dado un numero, devuelva el inverso del numero.
        //# Analisis: Para la solucion de este problema se requiere
        //# que el usuario ingrese el numero; luego, que el sistema
        //# procese y devuelva el inverso del numero.
        //
        //"""
        //        Entrada:                         Salida:
        //        Numero(n)                       Numero inverso(i)
        //
        //"""
        int n;
        int i = 0;
        int u;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        while(n > 0){
            u = n % 10;

            n /= 10;

            i = i * 10 + u;
        }
        System.out.println("El inverso es: " + i);
        System.out.println(n);


    }
}
