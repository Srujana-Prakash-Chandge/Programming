// Accept Directory Name from user
// Display name of all files in that dir and their size on screen

import java.io.*;
import java.util.*;

class Program50
{
    public static void main(String A[])
    {    
        Scanner sobj = new Scanner(System.in);
        String fdir = null;
        File fobj = null;
        String FileNames[] = null;

        System.out.println("Enter Directory Name:");
        fdir = sobj.nextLine();
        fobj = new File(fdir);

        try
        {
            FileNames = fobj.list();

            System.out.println("List of files in this dir:");
            for(int i = 0; i<FileNames.length; i++)
            {
                // Create the File object Of the Specific file present in the dir
                // fobj = directory, FileNames[i] = current file name
                // fiobj = represents that specific file
                File fiobj = new File(fobj, FileNames[i]);
                System.out.println("File Name : " + FileNames[i] + " , Size in Bytes: " + fiobj.length() );
            }
        }

        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}