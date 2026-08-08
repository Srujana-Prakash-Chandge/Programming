// Accept File Name from user
// Calculate checksum of that file and display on screen

import java.io.*;
import java.util.*;

class Program49
{
    public static void main(String A[])
    {    
        Scanner sobj = new Scanner(System.in);
        String fName = null;
        File fobj = null;
        FileInputStream fiobj = null;

        System.out.println("Enter File Name:");
        fName = sobj.nextLine();
        fobj = new File(fName);

        try
        {
           fiobj = new FileInputStream(fobj);

           int iRet = 0;
           int iSum = 0;
           byte Buffer[] = new byte[100];

           while((iRet = fiobj.read(Buffer))!= -1)
           {
                for(int i = 0; i<iRet; i++)
                {
                    iSum = iSum + Buffer[i];
                }
           }

           System.out.println("Checksum: "+ iSum);
           fiobj.close();
        }

        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}