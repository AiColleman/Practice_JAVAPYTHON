package While;

import java.sql.SQLOutput;
import java.util.Scanner;

public class problema44 {
    public static void main(String[] args){
        //# Enunciado: Obtener la cantidad de los primeros N numeros multiplos de 5.
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese
        //# un numero; luego, que el sistema devuelva la cantidad de numeros multiplos de 5.
        //
        //# Entrada: Numero(n)
        //
        //# Salida: Cantidad(c)

        int n;
        int s;
        int c = 0;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        s = 0;
        while(++s <= n){ // ++s preevalucion s = 1
            if (s % 5 == 0){
                c = c + 1;
            }
            //s++;
        }

        System.out.println("La cantidad de numeros multiplos de 5 es: " + c);
    }
}
