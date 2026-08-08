// Accept Directory Name from user
// Write data of all files along with its name and size of each into one newly created file as "Marvellous.txt"

import java.io.*;
import java.util.*;

class Program55
{
    public static void main(String A[])
    {
        Scanner sobj = new Scanner(System.in);

        String fdir = null;
        File fobj = null;
        String FileNames[] = null;

        FileInputStream fiobj = null;
        FileOutputStream foobj = null;

        System.out.println("Enter Directory Name:");
        fdir = sobj.nextLine();

        fobj = new File(fdir);

        try
        {
            FileNames = fobj.list();

            File fobjDest = new File("Marvellous.txt");
            fobjDest.createNewFile();

            foobj = new FileOutputStream(fobjDest);

            byte Buffer[] = new byte[100];

            for(int i = 0; i < FileNames.length; i++)
            {
                File fiobjtemp = new File(fobj, FileNames[i]);

                if(fiobjtemp.isFile())
                {
                    // Write the name of the current file
                    foobj.write(("File Name: " + FileNames[i] + "\n").getBytes());

                    // Write the size of the current file
                    foobj.write(("File Size: " + fiobjtemp.length() + " bytes\n").getBytes());

                    fiobj = new FileInputStream(fiobjtemp);

                    int iRet = 0;

                    // Read data from the current file
                    while((iRet = fiobj.read(Buffer)) != -1)
                    {
                        // Write the data into Marvellous.txt
                        foobj.write(Buffer, 0, iRet);
                    }

                    // Separate information of the next file
                    foobj.write("\n\n".getBytes());

                    fiobj.close();
                }
            }

            foobj.close();

            System.out.println("File name, size and data written into Marvellous.txt");
        }
        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}