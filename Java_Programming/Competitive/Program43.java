// Accept File Name from user and open than file in WRITE mode
// Write some data at the end of the File.

import java.io.*;
import java.util.*;

class Program43
{
    public static void main(String A[])
    {
        
        Scanner sobj = new Scanner (System.in);
        String fName = null;
        File fobj = null;
        FileOutputStream foobj = null;

        System.out.println("enter File name:");
        fName = sobj.nextLine();

        //Creates a File object representing the file.
        fobj = new File(fName);

        try
        {
           //Opening the File represented by fobj(stored in fobj)
           //true: append mode, instead of replacing the data.
           foobj = new FileOutputStream(fobj, true);

            System.out.println("Enter Data you want to write");
            String str = sobj.nextLine();

            // Convert the string stored in str into bytes and
            // write the data into the file foobj
            foobj.write(str.getBytes());

            foobj.close();
        }

        catch(Exception e)
        {
            System.out.println("Unable to open File");
        }
    }
}