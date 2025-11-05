import os
def create_txt_file(path):
    os.mkdirs(path,exist_ok=True)
    
    full_path = os.path.join(path,"file.txt")