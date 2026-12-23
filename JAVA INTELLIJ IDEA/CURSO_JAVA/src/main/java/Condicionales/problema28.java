package Condicionales;

import java.util.Scanner;
public class problema28 {
    public static void main (String[] args) {

        /*
        # Enunciado: Dados dos numeros enteros y un operador (+, -,*,/), devolver
        # la operacion de los dos numeros segun el operador ingresado. Considere que si
        # el segundo numero es cero y el operador es "/", no es divisible con el primer
        # numero, entonces devolver como resultado 0.

        # Analisis: para la solucion de este problema se requiere que el usuario
        # ingrese un operador y dos numeros. luego, que el sistema verifique la operacion
        # que debe realizar y devuelva el resultado de la operacion.

        """
        Entrada: Operador(op) , Numero (n1 y n2)
        Salida: Resultado(r)
        """
        */

        int n1;
        int n2;
        int r = 0;
        char op, a;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el primer numero: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el segundo numero: ");
        n2 = teclado.nextInt();

        System.out.println("Diga el operador: ");
        op = teclado.next().charAt(0);

//         if (op == '+'){
//             r = n1 + n2;
//         } else {
//             if (op == '-') {
//
//                 r = n1 - n2;
//             } else {
//                 if (op == '*') {
//                     r = n1 * n2;
//
//                 } else {
//
//                     if (op == '/') {
//
//                         if (n2 == 0) {
//                             r = 0;
//
//                         } else {
//                             r = n1 / n2;
//                         }
//                     }else{
//                         r = 404;
//                     }
//                 }
//
//
//             }
//
//         }
//
//        System.out.println("El resultado es: "+ r);
//
//
          // OPCION 2

//        if (op == '+'){
//            r = n1 + n2;
//        }else if (op == '-'){
//            r = n1 -n2;
//        }else if (op == '*'){
//            r = n1 * n2;
//        }else if (op == '/'){
//            if (n2 == 0 ){
//                r = 0;
//            } else{
//                r = n1 / n2;
//            }
//        }else{
//            r = 404;
//        }
//
//        System.out.println("El resultado es: " + r);

        // OPCION 3



        switch (op){
            case '+':
                r = n1 + n2;
                break;
            case '-':
                r = n1 - n2;
                break;
            case '*':
                r = n1 * n2;
                break;
            case '/':
                if (n2 == 0){
                    r = 0;
                    break;
                }else{
                    r = n1/n2;
                    break;
                }
            default:
                System.out.println(" operador invalido imbesil");
                break;
        }

        System.out.println("El resultado es: " + r);







    }
}