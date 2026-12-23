package While;

import java.util.Scanner;

public class problema48 {
    public static void main(String[] args){
        // Enunciado: Dados dos numeros, diga si son amigos. Recuerde que dos numeros son amigos
        //# si la suma de los divisores de uno de ellos es igual al otro y viceversa. Por ejemplo
        //# 220 y 284 son amigos.
        //# Divisores de 220 son: 1+2+4+5+10+11+20+22+44+55+110 = 284
        //# Divisores de 284 son: 1+2+4+71+142 = 220
        //
        //# Analisis: Para la solucion de este problema se requiere que el usuario
        //# ingrese dos numeros n1 y n2 luego, que el sistema verifique y devuelva
        //# si son o no amigos.
        //"""
        //        Entrada                         Salida
        //        Numeros(n1,n2)                  respuesta(r) - SON AMIGOS / NO SON AMIGOS
        //"""

        int n1, n2;
        int s1 = 0 , s2 = 0;
        int i;
        String r;

        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese el primer numero: ");
        n1 = teclado.nextInt();

        System.out.println("Ingrese el segundo numero: ");
        n2 = teclado.nextInt();

        i = 1;
        while(i <= n1/2){
            if (n1 % i == 0){
                s1 += i ;
            }
            i++;

        }

        i = 1;
        while(i <= n2/2){
            if (n2 % i == 0){
                s2 += i;
            }
            i++;
        }

        if (n1 == s2 && n2 == s1){
            r = "Son amigos";
        }else{
            r = "No son amigos";
        }

        System.out.println(r);
        System.out.println(s1);


    }
}
