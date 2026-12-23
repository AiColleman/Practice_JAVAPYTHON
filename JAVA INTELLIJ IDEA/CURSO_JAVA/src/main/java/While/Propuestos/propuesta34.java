package While.Propuestos;

import java.util.Scanner;

public class propuesta34 {
    public static void main(String[] args){
        //# Enunciado: Dado un numero, determinar cuantos digitos 0 contiene.

        int n;
        int d;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        int c = 0;
        while (n > 0){
            d = n % 10;
            if(d == 0){
                c++;
            }
            n /=10;
        }
        System.out.println("La cantidad de digitos cero es: " + c);
    }
}
