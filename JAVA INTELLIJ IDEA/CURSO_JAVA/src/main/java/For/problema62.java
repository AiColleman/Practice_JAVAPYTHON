package For;

import java.util.Scanner;

public class problema62 {
    public static void main(String[] args){
        //#Enunciado: Crear el algoritmo que indique si un numero es perfecto o no.
        //# Se dice que un numero es perfecto cuando la suma de sus divisores propios es igual al numero.
        //# por ejemplo: 6 es un numero perfecto porque sus divisores son 1, 2 y 3 y su suma es igual a 6.
        //# si el numero es 9, sus divisores son 1 y 3 y su suma es igual a 4, por lo tanto
        //# no es un numero perfecto.

        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un numero;
        //# luego, que el sistema devuelva si el numero es perfecto o no.
        //# Entrada               # Salida
        //# Numero(n)            Respuesta(r) - Es perfecto o no

        int n;
        String r;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();
        int d =0;
        String ld = " ";
        for(int i= 1; i < n; i++){
            if(n % i == 0){
                d += i;
                ld += i + " ";

            }
        }

        if(n == d){
            System.out.println("El numero es perfecto: "+ n + " "+d );
        }else{
            System.out.println("El numero no es perfecto " + n +" "+ d);
        }


        System.out.println("DIVISORES PROPIOS SON: " + ld);

    }
}
