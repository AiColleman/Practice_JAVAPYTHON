package While;

import java.util.Scanner;

public class problema41 {
    public static void main(String[] args){
        //## obtener la suma de los primeros N numeros naturales positivos.
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario
        //# ingrese un numero; luego, que el sistema realice el proceso para devolver la suma de
        //#  los N primeros numeros.
        //
        //# Entradaa: Numero(n);          Salida: Suma(s)

        int n;
        int s=0;
        int c = 0;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        while(++c <= n){ // ++c preevaluacion
            s = s + c;
            // c++;
            System.out.println(s);

        }

        System.out.println("La suma es: " + s);
    }
}
