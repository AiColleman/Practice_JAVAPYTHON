package Condicionales;

import java.util.Scanner;
public class problema29 {
    public static void main(String[] args) {


//        # Enunciado: Dada una letra, determinar si es una vocal.
//        #Analisis: para la solucion de este problema se requiere que el usuario ingrese una letra "l",
//        # luego que el sistema analice y determine si es una vocal.
//                """
//                Entrada: Letra(l)
//                Salida: Resultado(r)
//
        char l;
        String r= " ";
        Scanner teclado = new Scanner(System.in);

        System.out.println("Ingrese una letra: ");
        l = teclado.next().charAt(0);

        //OPCION 1

//        if (l == 'a' || l == 'A'){
//            r = " a es una vocal";
//        }else{
//            if (l == 'e' || l == 'E'){
//                r = "e es una vocal";
//            }else{
//                if(l == 'i' || l == 'I'){
//                    r = "i es una vocal";
//                }else{
//                    if (l == 'o' || l == 'O'){
//                        r = "o es una vocal";
//                    }else{
//                        if (l == 'u'|| l == 'U'){
//                            r = " u es una vocal";
//                        }else{
//                            r = " la letra es un consonante";
//                        }
//                    }
//                }
//
//            }
//        }
//
//        System.out.println(r);

        // OPCION 2

        switch (l){
            case 'a', 'A' :
                r = " a es una vocal";
                break;
            case 'e', 'E':
                r = "e es una vocal";
                break;
            case 'i', 'I':
                r = "i es una vocal";
                break;
            case 'o','O':
                r = "o es una vocal";
                break;
            case 'u', 'U':
                r = "u es una vocal";
                break;
            default:
                r = "No es una vocal";
        }


        System.out.println(r);
    }
}
