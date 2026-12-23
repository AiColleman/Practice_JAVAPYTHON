import java.util.Scanner;
public class Ecuacion {
    public static void main(String[] args)
    {
        double a, b, c, d, x1, x2;

        //Entrada
        Scanner teclado = new Scanner (System.in);
        System.out.print("a: ");
        a = teclado.nextDouble();

        System.out.print("b: ");
        b = teclado.nextDouble();

        System.out.print("c: ");
        c = teclado.nextDouble();

        // proceso

        d = Math.pow(b, 2.0) - 4.0 * a * c;

        if (a != 0 && d >= 0) {
            x1 = (-b + Math.pow(d, (1.0 / 2.0))) / 2 * a;
            x2 = (-b - Math.pow(d, (1.0 / 2.0))) / 2 * a;
        }
        else {
            x1 = 0;
            x2 = 0;
            }


        //salida

        System.out.print("");
        System.out.println("x1: " + x1);
        System.out.print("x2: "+ x2);




    }
}
