// Accept Directory Name from user
// Display name of all files in that dir which are regular

import java.io.*;
import java.util.*;

class Program51
{
    public static void main(String A[])
    {    
        Scanner sobj = new Scanner(System.in);
        String fdir = null;
        File fobj = null;
        String FileNames [] = null;

        System.out.println("Enter Directory Name:");
        fdir = sobj.nextLine();
        fobj = new File(fdir);

        try
        {
            FileNames = fobj.list();

            
            for(int i = 0; i<FileNames.length; i++)
            {
               File frobj = new File(fobj, FileNames[i]); 
               if(frobj.isFile())
               {
                 System.out.println("FileName : " + FileNames[i]); 
               }
               
            }
        }

        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}