package Condicionales;

import java.util.Scanner;

public class problema40 {
    public static void main(String[] args){
        //# Enunciado: Convierta a numeros romanos, numeros menores a 4000
        //# Analisis: para la solucion de este problema se requiere que el
        //# usuario ingrese el numero; luego, que el sistema convierta y devuelva
        //# el numero a romano.
        //"""
        //Entrada:                                 Salida:
        //Numero decimal (n)                      Numero romano (r)
        //"""
        //n = int(input("Ingrese el numero: "))

        int a,b,c,d,e,f,g,n;
        String r = " ";

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el numero: ");
        n = teclado.nextInt();

        a = n % 10;
        b = n /10;
        c = b % 10;
        d = b / 10;
        e = d % 10;
        f = d / 10;
        g = f % 10;

        // f e c a

        if (n <= 3999){
            switch (f){
                case 1:
                    r = "M";
                    break;
                case 2:
                    r = "MM";
                    break;
                case 3:
                    r = "MMM";
                break;
            }

            switch (e){
                case 1:
                    r = r + "C";
                    break;
                case 2:
                    r = r + "CC";
                    break;
                case 3:
                    r = r + "CCC";
                    break;
                case 4:
                    r = r + "CD";
                    break;
                case 5:
                    r = r +"D";
                    break;
                case 6:
                    r = r +"DC";
                    break;
                case 7:
                    r = r+ "DCC";
                    break;
                case 8:
                    r = r +"DCCC";
                    break;
                case 9:
                    r = r + "CM";
                    break;
            }

            switch (c){
                case 1:
                    r = r + "X";
                    break;
                case 2:
                    r = r + "XX";
                    break;

                case 3:
                    r = r + "XXX";
                    break;
                case 4:
                    r = r + "XL";
                    break;
                case 5:
                    r = r + "L";
                    break;
                case 6:
                    r = r + "LX";
                    break;
                case 7:
                    r = r + "LXX";
                    break;
                case 8:
                    r = r + "LXXX";
                    break;
                case 9:
                    r = r + "XC";
                    break;
            }

            switch (a){
                case 1:
                    r = r + "I";
                    break;
                case 2:
                    r = r + "II";
                    break;
                case 3:
                    r = r + "III";
                    break;
                case 4:
                    r = r + "IV";
                    break;
                case 5:
                    r = r + "V";
                    break;
                case 6:
                    r = r + "VI";
                    break;
                case 7 :
                    r = r + " VII";
                    break;
                case 8:
                    r = r + "VIII";
                    break;
                case 9:
                    r = r + "IX";
                    break;
            }
        }

        System.out.println("NUMERO ROMANO: " + r);


    }
}
