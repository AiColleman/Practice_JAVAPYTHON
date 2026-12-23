package While;

import java.util.Scanner;

public class problema46 {
    public static void main(String[] args){
        //# Enunciado: Dado un numero, determinar la cantidad de digitos pares que contiene.
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario
        //# ingrese un numero entero, luego, que el sistema verifique y devuelva la cantidad de
        //# digitos enteros que contiene el numero.
        //
        //# Entrada:  Numeros(n)
        //# Salida: Cantidad de digitos pares(c)

        int n;
        int c ;
        int u = 0;
        int d = 0;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        c =0;
        while(n > 0){ // n = 123456
//            u = n % 10;
//            n = n /10;
//            d = n % 10;
//            n = n /10;
//            c = n % 10;
//            n = n /10;
//            int um = n % 10;
//            n = n / 10;
//            int dm= n % 10;
//            n = n /10;
//            int cm = n % 10;
//            n = n /10;
//            c++;
            int v = n % 10; // saca


            if (v % 2 == 0){
                c++;
            }
            n = n / 10;  // elimina

            //System.out.println(u + "" + d + c + um + dm + cm + "n: " + n + c);

        }
        System.out.println("Cantidad de numeros pares: " + c);
    }
}
