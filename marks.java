import java.util.Scanner;
class marks{
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("please enter a number:");
        int marks = sc.nextInt();
        if (marks>=0 && marks <=49){
            System.out.println("fail");
        }
        else if (marks>=50 && marks <=74){
            System.out.println("pass");
        }
        else if (marks>=75 && marks <=99){
            System.out.println("good");
        }
        else if (marks==100){
            System.out.println("pass");
        }
        else{
            System.out.println("invalid");
        }
    }
}