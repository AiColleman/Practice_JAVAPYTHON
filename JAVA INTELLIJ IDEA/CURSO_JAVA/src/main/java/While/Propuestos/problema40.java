package While.Propuestos;

import java.util.Scanner;

public class problema40 {
    public static void main(String[] args){
        //# Enunciado: Dados dos numeros, obtener el MCD (maximo comun divisor), utilice el metodo de
        //# factorizacion simultanea
        //# recuerde, el maximo comun divisor es el divisor mayor comun de todos ellos.

        int n1;
        int n2;

        Scanner teclado = new Scanner(System.in);

        System.out.println("PRIMER NUMERO: ");
        n1 = teclado.nextInt();

        System.out.println("SEGUNDO NUMERO: ");
        n2 = teclado.nextInt();
        int a = 0;
        int b = 0;

//        int primo = 0;
//        int noprimo = 0;
//        int p = 2;
//        boolean esprimo = true;
//        int mcd = 1;
//
//        while(p < n1 && p < n2){
//
//            if(n1 % p ==0 && n2 % p == 0){
//                esprimo = false;
//                break;
//            }else {
//                n1 = n1 / p;
//                n2 = n2 / p;
//                mcd = m
//
//            }
//        }


        int mcd = 1;
        int divisor = 2;

        // El proceso sigue mientras el divisor no supere a los números
        while (divisor <= n1 && divisor <= n2) {

            // Verificamos si el divisor divide a AMBOS simultáneamente
            if (n1 % divisor == 0 && n2 % divisor == 0) {
                n1 = n1 / divisor;
                n2 = n2 / divisor;
                mcd = mcd * divisor; // Acumulamos el factor común

                // No incrementamos el divisor aquí porque
                // el mismo primo podría dividir otra vez.
            } else {
                divisor++; // Pasamos al siguiente posible factor
            }
        }

        System.out.println("El Máximo Común Divisor por factorización es: " + mcd);


    }
}
