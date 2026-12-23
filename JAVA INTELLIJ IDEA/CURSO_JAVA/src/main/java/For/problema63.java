package For;

import java.util.Scanner;
public class problema63 {
    public static void main(String[] args){
        //#Enunciado: Dado dos numeros, diga si son amigos o no. recuerde que dos numeros son amigos
        //# cuando la suma de los divisores del primer numero es igual al segundo numero y la suma de
        //# los divisores del segundo numero es igual al primer numero.
        //# Ejemplo: divisores de 220 son: 1 +2 +4 +5 +10 +11 +20 +22 +44 +55 +110 = 284
        //# divisores de 284 son: 1 +2 +4 +71 +142 = 220
        //# Analisis: Para la solucion de este problema se requiere que el usuario ingrese dos numeros;
        //# luego, que el sistema devuelva si los numeros son amigos o no.
        //# Entrada               # Salida
        //# Numero1(n1)          Respuesta(r) - Son amigos o no
        //# Numero2(n2)

        int n1;
        int n2;
        int sd1 = 0;
        int sd2 = 0;
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el primer numero: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el segundo numero: ");
        n2 = teclado.nextInt();

        for(int i = 1; i <= n1/2; i++){
            if (n1 % i == 0){
                sd1 += i;
            }
        }
        for(int i1 = 1; i1 <= n2/2; i1++){
            if(n2 % i1 == 0){
                sd2 += i1;
            }
        }

        if(sd1 == n2 && sd2 == n1){
            System.out.println("Los numeros son amigos");
        }else{
            System.out.println("Los numeros no son amigos");

        }



    }
}
