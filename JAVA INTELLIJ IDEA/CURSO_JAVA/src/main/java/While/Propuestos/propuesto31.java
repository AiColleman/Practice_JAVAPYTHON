package While.Propuestos;

import java.util.Scanner;

public class propuesto31 {
    public static void main(String[] args){
        //# Enunciado: Obtener el factorial de un numero, recuerde que el factorial de un numero es el
        //# producto de 1*2*3*...*n

        int n;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero (factorial): ");
        n = teclado.nextInt();
        int c = 1;
        int f = 1;

        while(c <= n){
            f = f * c;
            c++;
        }
        System.out.println("El valor del factorial es: " + f);

    }
}
