package While;

import java.util.Scanner;

public class problema43 {
    public static void main(String[] args){
        //## Dado un rango de numeros enteros, obtener la cantidad de numeros pares que
        //# contiene.
        //
        //# Analisis:  Para la solucion de este problema se requiere que el usuario ingrese
        //# el numero inicial y final luego, que el sistema procese y devuelva la cantidad
        //# de numeros pares que contiene el rango.
        //
        //## Entrada: Numero inicial (ni); Numero final(nf)
        //## Salida: Cantidad de pares(cp)

        int ni;
        int nf;
        int cp = 0;

        int i;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero inicial: ");
        ni = teclado.nextInt();

        System.out.println("Ingrese el numero final: ");
        nf = teclado.nextInt();

        i = ni + 1;
        while(i < nf){

            if ( i % 2 == 0){
                cp +=1;

            }
            i++;

        }
        System.out.println("La cantidad de numeros pares es: " + cp);
    }
}
