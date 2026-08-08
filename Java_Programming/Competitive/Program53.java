// Accept Directory Name from user
// Write data of all files into one newly created file as "Marvellous.txt"

import java.io.*;
import java.util.*;

class Program53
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
                    fiobj = new FileInputStream(fiobjtemp);

                    int iRet = 0;

                    while((iRet = fiobj.read(Buffer)) != -1)
                    {
                        foobj.write(Buffer, 0, iRet);
                    }

                    fiobj.close();
                }
            }

            foobj.close();

            System.out.println("Data of all files written into Marvellous.txt");
        }
        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}