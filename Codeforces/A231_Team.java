import java.util.Scanner;
public class A231_Team {
    public static void main(String[] args) {
        Scanner scan = new Scanner(System.in);
        int n = scan.nextInt();
        int x,y,z,cnt=0;
        
        for(int i=0; i<n; i++) {
            x = scan.nextInt();
            y = scan.nextInt();
            z = scan.nextInt();
            if(x+y+z>=2) cnt = cnt+1;
            else continue;
        }
        System.out.println(cnt);
        scan.close();
    }
}