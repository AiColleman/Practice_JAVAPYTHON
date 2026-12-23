package For;

import java.util.Scanner;

public class problema60 {
    public static void main(String[] args){
        //# Obtener suma de de pares e impares de los primeros N numeros enteros positivos.
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese un
        //# numero; luego, que el sistema devuelva la suma de pares e impares.
        //
        //# Entrada               # Salida
        //# Numero(n)            Suma de pares(sp)
        //#                      Suma de impares(si)

        int n;

        Scanner teclado = new Scanner(System.in);


        System.out.println("Ingrese el numero: ");
        n = teclado.nextInt();

        int sp = 0;
        int si = 0;

        for(int i = 1; i <= n; i++){
            if(i % 2 == 0){
                sp += i;
            }else{
                si += i;
            }
        }

        System.out.println("La suma de pares de " + n+ " son: "+sp);
        System.out.println("La suma de impares de " + n+ " son: "+si);
    }
}
