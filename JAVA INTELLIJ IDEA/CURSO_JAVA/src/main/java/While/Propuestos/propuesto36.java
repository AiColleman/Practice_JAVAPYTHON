package While.Propuestos;

import java.util.Scanner;

public class propuesto36 {
    public static void main(String[] args){
        //# Enunciado: Dado un nummero, determinar cual es el porcentaje de numeros pares, impares,
        //# y neutros(0) de los digitos

        int n;
        int c;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numer de 5 cifras: ");
        n = teclado.nextInt();

        int p = 0;
        int i = 0;
        int ne = 0;

        int a = 0;
        while (n > 0) {
            c = n % 10;
            a++;
            if (c == 0){
                ne += 1;
            }else{
                if (c % 2 == 0){

                    p += 1;
                }else{
                    i += 1;
                }
            }
            n /= 10;


        }
        double p1 = (double) (p * 100.0)/a; // par
        double p2 = (double) (i * 100.0)/a; //impar
        double p3 = (double) (ne * 100)/a; // neutro

        System.out.println("El porcentaje de digito par es: " + p1 + " %");
        System.out.println("El porcentaje del digito impar es: " + p2 + " %");
        System.out.println("El porcentaje de digito neutro es: " + p3 + " %");
        System.out.println("digitos total: " + a);
    }
}
