package While;

import java.util.Scanner;

public class problema42 {
    public static void main(String[] args) {
        //# Dado un rango de numeros enteros, obtener la cantidad de numeros enteros que
        //# contiene.
        //# Analisis: Para la solucion de este problema, se requiere que el usuario
        //# ingrese el numero inicial y final; luego, que el sistema procese y devuelva la
        //# cantidad de numeros enteros que contiene el rango.
        //
        //# Entrada: Numero Inicial(ni) ; Numero final(nf)
        //# Salida: Cantidad(c)

        int ni;
        int nf;
        int c ;
        int s = 0;

        Scanner teclado = new Scanner(System.in);

        System.out.println("INGRESE EL NUMERO INICIAL: ");
        ni = teclado.nextInt();

        System.out.println("INGRESE EL NUMERO FINAL: ");
        nf = teclado.nextInt();

        c = ni +1;

        while(c < nf){
            s = s + 1;
            c++;
        }
        System.out.println("El numero del intervalo de " + ni + " y " + nf + " es: " + s );

    }
}
