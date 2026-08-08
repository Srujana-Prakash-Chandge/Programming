// Accept File Name from user 
// and create new file of that name if its not existing

import java.io.*;
import java.util.*;

class Program44
{
    public static void main(String A[])
    {
        
        Scanner sobj = new Scanner(System.in);
        String fName = null;
        File fobj = null;

        System.out.println("Enter File Name:");
        fName = sobj.nextLine();

        fobj = new File(fName);

        try
        {
            if(fobj.exists())
            {
                //If the File exists do not create it again
                System.out.println("File Already Present, Hence cannot be Recreated");
            }
            else
            {
                // fobj represents the file entered by the user.
                // createNewFile() uses fobj to create that file if it does not already exist.
                // Internally, it asks the operating system to create a new empty file.
                fobj.createNewFile();
                System.out.println("File Created. Check you current dir");
            }
        }

        catch(Exception e)
        {
            System.out.println("Unable to create File");
        }
    }
}