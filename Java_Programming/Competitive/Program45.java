// Accept Directory Name from User
// and Display all Names of Files from that Directory

import java.io.*;
import java.util.*;

class Program45
{
    public static void main(String A[])
    {    
        Scanner sobj = new Scanner(System.in);
        String Fdir = null;
        File fobj = null;
        String Filenames [] = null;

        System.out.println("Enter Directory Name:");
        Fdir = sobj.nextLine();

        /* Creates a File object using the directory name.
        Now fobj represents that directory.
        Important: This does not open the directory.
        It simply creates a Java File object that represents it. */
        fobj = new File(Fdir);

        try
        {
            //list gets the names of everything inside that dir
            //list() returns their names and stores in in Filenames (that why it is a string array)
            Filenames = fobj.list();

            System.out.println("File in your Directory are:");
            for(int i = 0; i < Filenames.length; i++)
            {
                System.out.println(Filenames[i]);
            }
        }
        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}