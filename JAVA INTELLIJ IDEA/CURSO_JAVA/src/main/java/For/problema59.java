package For;

import java.util.Scanner;

public class problema59 {
    public static void main(String[] args){
        //#Enunciado : Obtener la cantidad de los primeros N numeros multiplos de 5.
        //# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un numero;
        //# luego, que el sistema realice el proceso para devolver la cantidad de numeros multiplos de 5.
        //# Entrada:                      Salida:
        //# Numero(n)                     Cantidad(c)

        int n;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el primer numero: ");
        n = teclado.nextInt();

        int cm = 0;

//        for(int i = 1; i <= n; i++ ){
//            if (i % 5 == 0){
//                cm += 1;
//            }
//        }

        for(int i = 1; i<=n;i+=5 ){
            cm += 1;
        }

        System.out.println("La cantidad de numeros multiplos de 5 son: "+cm);

    }
}
