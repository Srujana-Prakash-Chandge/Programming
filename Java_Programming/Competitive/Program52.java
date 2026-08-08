// Accept Directory Name from user
// Write names of all files from that dir into one newly created file as "Marvellous.txt"

import java.io.*;
import java.util.*;

class Program52
{
    public static void main(String A[])
    {    
       Scanner sobj = new Scanner(System.in);
       String fdir = null;
       File fobj = null;
       String Filenames[] = null;
       FileOutputStream foobj = null;

        System.out.println("Enter Directory Name");
        fdir = sobj.nextLine();
        fobj = new File(fdir);
        

        try
        {
            Filenames = fobj.list();

            //Create a file object (fobjdDest) to represent Marvellous.txt
            //This only creates the Java File object. It does not create the actual file yet.
            File fobjDest = new File("Marvellous.txt");

            //Creates an actual empty Marvellous.txt File
            fobjDest.createNewFile();

            //FileOutputStream opens a connection to Marvellous.txt for writing bytes.
            //foobj is the stream through which data is written.
            foobj = new FileOutputStream(fobjDest);

            for(int i = 0; i<Filenames.length; i++)
            {
                foobj.write((Filenames[i] + "\n"). getBytes());
            }

            foobj.close();

         System.out.println("File names written into Marvellous.txt");

        }
        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}