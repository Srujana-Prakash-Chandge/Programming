// Accept File Name from user and open than file

import java.io.*;
import java.util.*;

class Program41
{
    public static void main(String A[])
    {

        Scanner sobj = new Scanner(System.in);
        String fName = null;
        

        System.out.println("Enter the File Name:");
        fName = sobj.nextLine();
        File fobj = new File(fName);

        try
        {
            
            FileInputStream fiobj = new FileInputStream(fobj);
            System.out.println("File opened successfully");
            fiobj.close();
        }
        catch(Exception e)
        {
            System.out.println("Unable to open file");
        }


    }
}