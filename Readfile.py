#writing a file to check its existence
import os 
import json 
import csv

txt_Data="\nHello, this is a sample text file.\nThis file is created to demonstrate file existence check in Python." 
employees = ["Avinash","Vikash","Ritesh","Suresh"]

employee2 = {
    "name": "Ramesh",
    "age": 28,
    "department": "Sales"
}

employee3 = [
    ["Name", "Age", "Department"],
    ["Ramesh", 28, "Sales"],
    ["Suresh", 32, "HR"],
    ["Vikash", 26, "IT"]        
]


file_path = "output.txt"  



if os.path.exists(file_path):
    print(f"The file {file_path} exists.")

    # Read the existing json data
    with open(file_path, 'r') as file:
        content = file.read()
    print("File Content:")
    print(content)

    # overwrite json data
    with open(file_path, 'w') as file:
        json.dump(employee2, file,indent=4)
        print(f"Employee data has been written to {file_path}.")

## append list data
    with open(file_path, 'a') as file:
        for emp in employees:
            file.write(f"\n{emp}\n")  
        print(f"The file {file_path} exists.")

        # append text data

    with open(file_path, 'a') as file:
        file.write(txt_Data)
        print(f"File '{file_path}' has been created and data written to it.")
## append CSV data

    with open(file_path, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(employee3)
        print(f"Employee CSV data has been appended to {file_path}.")

## Read the text file content
    with open(file_path, 'r') as file:
        content = file.read()
    print("File Content:")
    print(content)


else:
    with open(file_path, 'a') as file:
        file.write(txt_Data)
        print(f"File '{file_path}' has been created and data written to it.")



