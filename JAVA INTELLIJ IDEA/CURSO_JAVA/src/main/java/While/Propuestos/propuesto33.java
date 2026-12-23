package While.Propuestos;

import java.util.Scanner;

public class propuesto33 {
    public static void main(String[] args){
        //# Enunciado: Calcular la suma y el producto de los N primeros numeros naturales,
        //# multiplos de 3.

        int n;
        int s = 0;
        int p = 1;

        int c = 1;

        Scanner teclado = new Scanner(System.in);

        System.out.println("INGRESE UN NUMERO NATURAL: ");
        n = teclado.nextInt();

        while (c <= n){
            if (c % 3 == 0){
                s = s + c;
                p = p * c;
            }

            c++;
        }
        System.out.println("La suma de los N numeros es: " + s);
        System.out.print("El producto de los N numeros es: " + p);



    }
}
