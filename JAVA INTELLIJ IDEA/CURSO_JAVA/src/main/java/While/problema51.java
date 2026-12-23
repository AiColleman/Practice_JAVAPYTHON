package While;

import java.util.Scanner;

public class problema51 {
    public static void main(String[] args) {
        //# Enunaciado: Obtenga el cociente y el residuo de una division mediante restas sucesivas, por
        //# ejemplo si el dividendo es 3989 y el divisor es 1247, entonces.
        //"""
        //            3989 - 1247 = 2742  R(1)
        //            2742 - 1247 = 1495  R(2)
        //            1495 - 1247 = 248  R(3)
        //
        //"""
        //# Ya no se puede seguir restando, pues 248 es menor a 1247, entonces el cociente es el
        //# numero de veces restado (3) y el residuo es el ultimo numero obtenido (248).
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese la temperatura
        //# luego, que el sistema verifique y determine el clima.
        //
        //"""
        //        Entrada                     salida
        //        Numerador (n)               Cociente (c)
        //        Denominador (d)             Residuo (r)
        //
        //"""

        int n;
        int d;
        int r = 0;
        int c = 0;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numerador: ");
        n = teclado.nextInt();

        System.out.println("Ingrese el denominador: ");
        d = teclado.nextInt();


//        while(c > d){
//            c = n - d;
//            if (c > d){
//                c = c - d;
//                r +=1;
//            }else if(c > d){
//                c = c - d;
//                r += 1;
//            }else{
//                c = c;
//                r += 1;
//            }
//
//
//        }
//
//        System.out.println("El cociente es: " + c);
//        System.out.println("El residuo es: " + r);

        while (n >= d){
            n = n - d;
            c += 1;
        }
        r = n;
        System.out.println("El cociente es: " + c);
        System.out.println("El residuo es: " + r);







    }
}
