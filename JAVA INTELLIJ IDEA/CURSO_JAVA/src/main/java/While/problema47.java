package While;

import java.util.Scanner;

public class problema47 {
    public static void main(String[] args) {
        // #  Enunciado: Dado un numero, devolver el digito mayor
        //# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un
        //# numero entero; luego que el sistema verifique y devuelva el digito mayor.
        //
        //# Entrada: Numero(n)
        //# Salida: Digito mayor(dm)

        int n;
        int u = 0;


        int dm;

        Scanner teclado =  new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n =  teclado.nextInt();

        dm = 0;
        while(n>0){ //123
            u = n % 10; // saca el ultimo 3
            //n = n / 10; // elimina 3
            if (u > dm){
                dm = u;
                //n = n / 10;
            }
            n = n / 10;

        }

        System.out.println("El digito mayor es: " + dm);



    }
}
