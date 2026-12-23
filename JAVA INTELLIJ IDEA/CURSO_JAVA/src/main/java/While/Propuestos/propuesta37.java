package While.Propuestos;

import java.util.Scanner;

public class propuesta37 {
    public static void main(String[] args){
        //# Enunciado: Dado un rango de numeros determine cuantos numeros primos contiene.

        int n1;
        int n2;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el primer valor: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el valor final: ");
        n2 = teclado.nextInt();

        int i = n1 + 1;
        String listaPrimos = " ";
        String listanp = " ";
        int primo = 0;
        int noprimo = 0;

        while(i < n2){
            int p = 2; // se reinicia al probar un nuevo numero, 1 es no primo
            boolean esprimo = true;

            if(i == 1){
                esprimo = false;

            }

            while(p < i){
                if(i % p == 0){
                    esprimo = false;
                    break;
                }
                p++;
            }

            if (esprimo){
                primo++;
                listaPrimos += i + " ";

            }else{
                noprimo++;
                listanp += i + " ";
            }

            i++;
        }




        System.out.println("La cantidad de numeros primos es: " + primo);
        System.out.println("La cantidad de numeros no primos es: " + noprimo);
        System.out.println("Primos " + listaPrimos);
        System.out.println("No primos "+ listanp);

    }
}
