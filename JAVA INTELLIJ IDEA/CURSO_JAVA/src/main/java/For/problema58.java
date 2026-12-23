package For;

import java.util.Scanner;

public class problema58 {
    public static void main(String[] args){
        //#  Enunciado: Dado un rango de numeros enteros, obtener la cantidad de numeros
        //# pares que contiene.
        //
        //# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese
        //# el numero inicial y final luego, que el sistema realice el proceso para devolver
        //# la cantidad de numeros pares que hay entre ellos.
        //# Entrada:                      Salida:
        //# Numero(n1)                    Cantidad(cp)
        //# Numero(n2)

        int n1;
        int n2;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero inicial: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el numero final: ");
        n2 = teclado.nextInt();

        //int i = n1 + 1;

        int cp = 0;

        for( int i = n1 + 1; i < n2; i++){
            if (i % 2 == 0){
                cp += 1;
            }

        }
        System.out.println("La cantidad de numeros pares de "+ n1 + " y "+n2 + " son: " + cp);
    }
}
