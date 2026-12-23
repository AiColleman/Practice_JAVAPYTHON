package Condicionales;

import java.util.Scanner;

public class propuesto23 {
    public static void main(String[] args){
        //# Enunciado: Dados los siguientes operadores  aritmeticos (+,-,*,/)
        //# devuelva el nombre del operador.

        String op;
        String n;

        Scanner teclado = new Scanner(System.in);
        System.out.print("Ingrese el operador (+,-,*,/): ");
        n = teclado.next();

        switch (n){
            case "+":
                op = "Suma";
                break;
            case "-":
                op = "Resta";
                break;
            case "*":
                op = "Multiplicacion";
                break;
            case "/":
                op = "Division";
                break;
            default:
                op = "Operador invalido";
        }
        System.out.println("EL operador es: "+op);

    }
}
