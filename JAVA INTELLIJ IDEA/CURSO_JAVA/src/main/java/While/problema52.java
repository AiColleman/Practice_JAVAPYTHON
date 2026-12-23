package While;

import java.util.Scanner;

public class problema52 {
    public static void main(String[] args){
        //# Enunciado: Determine si un numero es capicua o no. Se dice que un numero capicua es aquel
        //# que al invertir sus cifras da el mismo numero, por ejemplo, 12321 invertido es 12321,
        //# entonces es un numero capicua.
        //# Analisis: Para la solucion de este problema, se requiere que el usuario ingrese un
        //# numero; luego, que el sistema verifique y determine si es o no capicua.
        //
        //# Entrada: Numero(n)
        //# Salida: Respuesta(r) -ES CAPICUA  -NO ES CAPICUA

        int n;
        int c;
        int i = 0;
        int or;
        String r;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese un numero: ");
        n = teclado.nextInt();
        or = n;
        while(n > 0){
            c = n % 10;
            i = i * 10 + c;
            n /= 10;

        }
        if (or == i ){
            r = "El numero es CAPICUA";
        }else{
            r = "El numero es NO CAPICUA";
        }
        System.out.println(r);
    }
}
