// Accept 2 file names from user
// open first file and create new file (second name)
// copy the data from first file into newly created file

import java.io.*;
import java.util.*;

class Program46
{
    public static void main(String A[])
    {    
        Scanner sobj = new Scanner (System.in);
        File fobjs = null;
        File fobjd = null;
        String FnameSrc = null;
        String FnameDest = null;
        FileInputStream fiobjsrc = null;
        FileOutputStream foobjdest = null;

        System.out.println("Enter Source File:");
        FnameSrc = sobj.nextLine();

        System.out.println("Enter the Destinaltion File");
        FnameDest = sobj.nextLine();

        fobjs = new File(FnameSrc);
        fobjd = new File(FnameDest);

        try
        {
            fiobjsrc = new FileInputStream(fobjs);
            foobjdest = new FileOutputStream(fobjd);

            fobjd.createNewFile();

            int iRet = 0;

            byte Buffer[] = new byte[100];
            while((iRet = fiobjsrc.read(Buffer))!= -1)
            {
                foobjdest.write(Buffer, 0, iRet);
            }

            fiobjsrc.close();
            foobjdest.close();

            
        } 
        

        catch(Exception e)
        {
            System.out.println("Unable");
        }
    }
}