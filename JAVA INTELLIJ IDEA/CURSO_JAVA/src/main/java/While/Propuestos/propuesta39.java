package While.Propuestos;

import java.util.Scanner;

public class propuesta39 {
    public static void main(String[] args){
        //# Enunciado: Dados dos numeros, obtener el MCD (maximo comun divisor), utilice el metodo de
        //# Euclides (divisiones sucesivas).

        int n1;
        int n2;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el primer numero: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el segundo valor: ");
        n2 = teclado.nextInt();


        int a = n1, b = n2, c = 0;



        while(b != 0) {
            c = a % b;
            a = b;
            b = c;



        }

        System.out.println("El maximo comun divisor es: "+ a );



    }
}
