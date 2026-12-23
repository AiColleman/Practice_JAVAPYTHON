package For;

import java.util.Scanner;

public class problema56 {
    public static void main(String[] args){
        //## Enunciado: Obtener la suma de los primeros N numeros naturales positivos.
        //# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un numero;
        //# luego, que el sistema realice el proceso para devolver la suma de los N primeros numeros.
        //# Entrada:                      Salida:
        //# Numero(n)                     Suma(s)

        int n;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        int s = 0;
        for(int i = 1; i <= n; i++ ){
            s = s + i;
        }

        System.out.println("La suma de los "+n + " primeros numeros son: "+ s);

    }
}
