#writing a file to check its existence
import os  
txt_Data="\nHello, this is a sample text file.\nThis file is created to demonstrate file existence check in Python." 
file_path = "output.txt"  


with open(file_path, 'a') as file:
    file.write(txt_Data)
    print(f"File '{file_path}' has been created and data written to it.")
    


