// Accept File Name from user and open than file
// and Display the content of it on the Screen

import java.io.*;
import java.util.*;

class Program42
{
    public static void main(String A[])
    {
        Scanner sobj = new Scanner(System.in);
        String Fname = null;
        File fobj = null;
        FileInputStream  fiobj = null;

        System.out.println("Enter the File Name:");
        Fname = sobj.nextLine();   //This will store file name

        //Creates the File object using the Filename stored in Fname, Does not open the FIle
        fobj = new File(Fname);   


        try
        {
            fiobj = new FileInputStream(fobj);

            int iRet = 0;

            //Creates a byte array called Buffer with a capacity of 100 bytes.
            byte Buffer[] = new byte[100];


            //reads data from the file fiobj and puts it into buffer
            //Number of bytes read is stored into iRet
            //Read file repeatedely, -1 means end of the file is reached. 
            //If iRet = 11, iRet!=-1 is true, it keep the loop going
            //As soon as end of file is reached, iRet = -1, which is false so the lopps stops
            while((iRet = fiobj.read(Buffer)) != -1)
            {

                //Converts the bytes from Buffer into String
                //Buffer : Data that was read
                // 0 : Start from Index 0
                //iRet = use only the number of bytes actually read
                System.out.println(new String(Buffer, 0, iRet));
            }

            //Closes the FileInputStream.
            fiobj.close();
        }
        catch(Exception e)
        {
            System.out.println("Unable to open File");
        }
    }
}