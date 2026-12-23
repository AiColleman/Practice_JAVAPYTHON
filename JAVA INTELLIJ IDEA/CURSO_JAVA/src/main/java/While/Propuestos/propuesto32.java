package While.Propuestos;

import java.util.Scanner;

public class propuesto32 {
    public static void main(String[] args){
        //# Enunciado:  Dado un rango de numeros enteros, obtener la cantidad de numeros pares e
        //# impares que contiene el rango, sin considerar los multiplos de 5.

        int n1;
        int n2;
        int p = 0;
        int i = 0;
        int a;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero inicial: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el numero final: ");
        n2 = teclado.nextInt();

//        a = n1 + 1;
//        while(a < n2){
//            if (a % 2 == 0){
//                p = p + 1;
//            }else{
//                if (a % 5 == 0){
//                    int u = 0;
//                }else{
//                    i = i + 1;
//                }
//
//            }
//            a++;
//
//        }
        a = n1 + 1;
        while(a < n2){
            // 1. Primero filtramos: ¿ES MÚLTIPLO DE 5?
            // Si NO lo es, recién ahí contamos pares e impares
            if (a % 5 != 0) {
                if (a % 2 == 0) {
                    p = p + 1;
                } else {
                    i = i + 1;
                }
            }

            // El incremento SIEMPRE debe ejecutarse para pasar al siguiente número
            a++;
        }

        System.out.println("Cantidad de numeros pares: " + p);
        System.out.print("Cantidad de numeros impares: " + i);
    }
}
