package For;

import java.util.Scanner;

public class problema61 {
    public static void main(String[] args){
        //# Hallar el cuadrado de un numero usando la siguiente relacion: n^2 = 1 + 3 + 5 + ... + (2n - 1)
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un numero;
        //# luego, que el sistema devuelva el cuadrado del numero ingresado.
        //# Entrada               # Salida
        //# Numero(n)            Cuadrado(c)

        int n;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();
        int c = 0;

        int nf = 2*n - 1;
        for(int i = 1; i <= nf; i += 2){
            c += i;
        }

        System.out.println("El cuadrado del numero ingresado es: " +c);
    }
}
