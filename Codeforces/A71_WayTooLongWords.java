import java.util.Scanner;
public class A71_WayTooLongWords {
    public static void main(String[] args) {
        Scanner scan = new Scanner(System.in);
        int n = scan.nextInt();
        for(int i=0; i<n; i++) {
            String s = scan.next();
            if(s.length()<=10) System.out.println(s);
            else {
                System.out.println(s.charAt(0) + Integer.toString(s.length()-2) + s.charAt(s.length()-1));
            }
        }
        scan.close();
    }
}
