package While;

import java.util.Scanner;

public class problema50 {
    public static void main(String[] args){
        //# Enunciado: Crear un algoritmo que indique si un numero es cubo
        //# perfecto (anstrong) o no, se dice que un numero es cubo perfecto
        //# si al sumar los cubos de sus digitos dan el mismo numero
        //# por ejemplo 153, los cubos de sus digitos 1^3 + 5^3 + 3^3 = 153,
        //# el numero 153 es cubo perfecto.
        //
        //# Analisis: Para la solucion de este problema, se requiere que el
        //# el usuario ingrese el numero y el sistema procesa y determina
        //# si es o no un cubo perfecto.
        //
        //# Entrada: Numero(n)
        //# Salida: Respuesta(r);  -CUBO PERFECTO  -NO ES CUBO PERFECTO

        int n;
        String r;
        int d ;
        int o = 0;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();

        int original = n;

        while(n > 0){
            d = n % 10;
            o += (int) Math.pow(d,3);
            n /= 10;
        }
        if (original == o){
            r = "El numero es un cubo perfecto";

        }else{
            r = "El numero no es un cubo perfecto";
        }
        System.out.println(r);
        System.out.println("EL CUBO" + o);



    }
}
