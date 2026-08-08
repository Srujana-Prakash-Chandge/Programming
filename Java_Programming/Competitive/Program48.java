// Accept Directory Name from user
// & create that Directory

import java.io.*;
import java.util.*;

class Program48
{
    public static void main(String A[])
    {    
        Scanner sobj = new Scanner(System.in);
        String fdir = null;
        File fobj = null;

        System.out.println("Enter Directory Name:");
        fdir = sobj.nextLine();
        fobj = new File(fdir);

        try
        {
           if(fobj.exists())
           {
                System.out.println("It already exists");
           }
           else
           {
                fobj.mkdir();
                System.out.println("Directory Created Successfully ");
           }

        }
        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}