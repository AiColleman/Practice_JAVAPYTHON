package While;

import java.util.Scanner;

public class tablaDel8 {
    public static void main(String[] args){

        int n;
        int k = 0;
        int r;
        Scanner teclado = new Scanner(System.in);



        System.out.println("Ingrese el numero a multiplicar: ");
        n = teclado.nextInt();

        System.out.println("Tabla de multiplicar de: "+n);

        while(++k <= 12){
            r = n * k;

            System.out.println(k + " * " + n + " = " + r);

        }

        System.out.println("fin");
    }

}
