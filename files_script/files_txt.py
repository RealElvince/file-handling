import os
def create_txt_file(path):
    os.makedirs(path,exist_ok=True)
    
    full_path = os.path.join(path,"file.txt")

    try:
        with open(full_path,"x") as f:
            f.write("This is a python project for creating,updating and deleting files. \n")
        
        print(f"File created successfully at: {full_path}")
    
    except FileExistsError:
        print("File already exists!")
    
    except FileNotFoundError:
        print("The directory 'data' is not found!")

create_txt_file(r"C:\Users\elvin\Desktop\Projects\file_handling\data")
        
    
