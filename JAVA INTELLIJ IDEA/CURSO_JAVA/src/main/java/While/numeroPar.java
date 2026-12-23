package While;

public class numeroPar {
    public static void main(String[] args){
        int n;
        boolean ok;
        n = Integer.parseInt(args[0]);
        ok = (n%2 ==0) & (n % 5 == 0);
        System.out.println("n = " + n);
        System.out.println("condicion = " + Boolean.toString(ok));
    }
}
