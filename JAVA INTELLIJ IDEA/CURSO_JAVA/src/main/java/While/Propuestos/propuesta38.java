package While.Propuestos;

import java.util.Scanner;

public class propuesta38 {
    public static void main(String[] args) {
        //# Enunciado: Dado un rango de numeros, determine cuantos numeros capicua hay.
        int n1;
        int n2;
        int i;
        int e;
        int d;
        int n;
        String c = " ";
        String nc = " ";
        int kc = 0;
        int knc = 0;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el primer valor: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el valor final: ");
        n2 = teclado.nextInt();

        i = n1 + 1;
        int a;

        while (i < n2) {

            e = 0;
            n = i;
            a = i;
            while (a > 0) {
                d = a % 10;
                e = e * 10 + d;
                a /= 10;
            }
            //System.out.println("Inverso: " + e);
            if (e == n) {
                kc++;
                c += n + " ";
            } else {
                knc++;
                nc += n + " ";
            }
            i++;
        }

        System.out.println("la cantidad de numeros capicuas es : " + kc);
        System.out.println("La cantidad de numeros no capicuas es: " + knc);

        System.out.println("Los numeros capicuas son: " + c);
        System.out.println("Los numeros no capicuas son: " + nc);
    }
}
