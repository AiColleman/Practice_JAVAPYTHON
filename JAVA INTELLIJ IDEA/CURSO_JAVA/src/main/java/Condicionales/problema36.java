package Condicionales;

import java.util.Scanner;

public class problema36 {
    public static void main(String[] args){
        //#Enunciado:  Una empresa ha establecido diferentes precios para sus productos,
        //# segun la calidad.
        //
        //"""
        //                                calidad
        //                    producto    1     2         3
        //                        1   5000    4500      4000
        //                        2   4500    4000      3500
        //                        3   4000    3500      3000
        //"""
        //# Cree un programa que devuelva el precio a pagar por un producto y una calidad dada.
        //#Analisis: para la solucion de este problema, se requiere que el usuario ingrese la
        //# calidad y el producto, luego el sistema verifica y determina el precio.
        //# Entrada: Calidad(c), Producto(p) ;        Salida: Precio(precio)

        int c, p, precio = 0;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese la calidad: ");
        c = teclado.nextInt();
        System.out.println("Ingrese el producto: ");
        p = teclado.nextInt();

        switch (p){
            case 1:
                switch (c){
                    case 1:
                        precio = 5000;
                        break;
                    case 2:
                        precio = 4500;
                        break;
                    case 3:
                        precio = 4000;
                        break;
                    default:
                        precio = 0;
                        break;
                }

                break;

            case 2:
                switch (c){
                    case 1:
                        precio = 4500;
                        break;
                    case 2:
                        precio = 4000;
                        break;
                    case 3:
                        precio = 3500;
                        break;
                    default:
                        precio = 0;
                        break;
                }
                break;
            case 3:
                switch (c){
                    case 1:
                        precio = 4000;
                        break;
                    case 2:
                        precio = 3500;
                        break;
                    case 3:
                        precio = 3000;
                        break;
                    default:
                        precio = 0;
                        break;

                }
                break;
            default:
                System.out.println("Error producto");
                break;




        }
        System.out.println(precio);
    }
}
