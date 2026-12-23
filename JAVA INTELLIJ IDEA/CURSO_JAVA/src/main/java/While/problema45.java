package While;

import java.util.Scanner;

public class problema45 {
    public static void main(String[] args){
        //# Enunciado: Dado un numero, determinar cuantos digitos tiene.
        //
        //# Analisis:  para la solucion de este problema se requiere que el usuario ingrese un
        //# numero entero; luego que el sistema verifique y determine la cantidad de digitos
        //# que contiene.
        //
        //# Entrada: Numero(n);       Salida: Cantidad de digitos(c)

        int n;
        int c;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        c = 0;
        while (n>0){
            n = n / 10;
            c++;
        }
        System.out.println("La cantidad de digitos es: " + c);
    }
}
