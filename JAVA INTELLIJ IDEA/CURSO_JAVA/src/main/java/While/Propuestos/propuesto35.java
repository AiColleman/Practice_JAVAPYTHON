package While.Propuestos;

import java.util.Scanner;

public class propuesto35 {
    public static void main(String[] args){
        /// # Enunciado: Se requiere saber si existe un determinado digito en un numero dado.

        int n;
        int m;
        int d;
        String r = "No esta el digito";

        Scanner teclado = new Scanner(System.in);

        System.out.println("INGRESE UN NUMERO: ");
        n = teclado.nextInt();

        System.out.println("INGRESE UN DIGITO PARA VERIFICAR: ");
        m = teclado.nextInt();

        while(n > 0){
            d = n % 10;
            if(m == d){
                r = "EL DIGITO ESTA EN EL NUMERO";
            }
            n /= 10;
        }
        System.out.println(r);
    }
}
