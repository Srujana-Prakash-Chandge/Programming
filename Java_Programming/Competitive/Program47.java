// Accept file from user
// Check whether the file is regular or not

import java.io.*;
import java.util.*;

class Program47
{
    public static void main(String A[])
    {    
        Scanner sobj = new Scanner(System.in);
        String fName = null;
        File fobj = null;

        System.out.println("Enter File:");
        fName = sobj.nextLine();
        fobj = new File(fName);

        try
        {
            //checks existance of the file
            if(fobj.isFile())
            {
                //it is a regular file
                System.out.println("Regular File");
            }
            else
            {
                //It is a dir or simple the file does not exists
                System.out.println("Not a Regular File");
            }
        }
        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}