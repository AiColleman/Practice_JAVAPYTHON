package For;

import java.util.Scanner;

public class problema57 {
    public static void main(String[] args){
        //# Dado un rango de numeros enteros, obtener la cantidad de numeros enteros que contiene.
        //
        //# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese
        //# dos numeros enteros; luego, que el sistema realice el proceso para devolver
        //# la cantidad de numeros enteros que hay entre ellos.
        //
        //# Entrada:                      Salida:
        //# Numero(n1)                    Cantidad(c)
        //# Numero(n2)

        int n1;
        int n2;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero inicial: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el numero final: ");
        n2 = teclado.nextInt();

        int c = 0;
        int i;
        for(i = n1 + 1; i < n2; i++){
            c = c + 1;

        }
        System.out.println("La cantidad de numeros del rango "+ n1 + " y " + n2 + " es: "+ c);
    }
}
