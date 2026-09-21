import java.util.Scanner;
public class A282_Bit {
    public static void main(String[] args) {
        Scanner scan = new Scanner(System.in);
        int n = scan.nextInt(), i, cnt=0;
        String line;

        for(i=0; i<n; i++) {
            line = scan.next();
            if(line.contains("++")) cnt++;
            else cnt--;
        }
        System.out.println(cnt);
        scan.close();
    }
}
