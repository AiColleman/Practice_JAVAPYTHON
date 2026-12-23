package Condicionales;

import java.util.Scanner;

public class problema34 {
    public static void main(String[] args) {
        //# Enunciado: Determine el importe a pagar para el examen de admision de una
        //# universidad, cuyo valor depende del nivel socioeconomico y el colegio
        //# de procedencia.
        //"""
        //
        //                    colegio             nivel social
        //                                         | A | B| C|
        //                    nacional            300 | 200 |100
        //                    particular          400 | 300 |200
        //"""
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese,
        //# el colegio y el nivel socioeconomico; luego, que el sistema verifique y determine
        //# el monto a pagar.
        //# Entrada: Colegio (c), Nivel(n);  Salida : Monto a pagar(mp)

        String c;
        char n;
        String a = "";
        int mp = 0;

        Scanner teclado = new Scanner(System.in);

        System.out.print("Ingrese el colegio de procedencia: (nacional/particular): ");
        c = teclado.next().toLowerCase();

        System.out.print("Ingrese el nivel socioeconomico:(a/b/c): ");
        n =  teclado.next().charAt(0);

        if (c == "nacional"){
            if (n == 'a'){
                mp = 300;
            }else if (n == 'b'){
                mp = 200;
            }else if (n == 'c'){
                mp =  100;
            } else {
                a = "El nivel socioeconomico no es correcto";
            }
        }else{
            if (n == 'a'){
                mp = 400;
            }else if (n == 'b'){
                mp = 300;
            }else if (n == 'c'){
                mp = 200;
            }else{
                a = "El nivel socioeconomico no es correcto";

            }
        }
        System.out.println("El monto a pagar es: "+ mp);
        System.out.println(a);
    }
}
