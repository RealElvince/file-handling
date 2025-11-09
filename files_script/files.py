import os
import csv
import json

class FileHandler:
    def __init__(self,path,data):
        self.path = path
        self.data = data
        os.makedirs(os.path.dirname(self.path),exist_ok=True)

    
    def create_txt_files(self):
        for text in self.data:
            with open(self.path,"a") as f:
                f.write(text)
        print("Txt file created successfully!")

    def create_csv_files(self):
        with open(self.path,"a") as f:
            writer = csv.writer(f)
            writer.writerows(self.data)
        print("CSV file created successfully!")

    def create_json_files(self):
        with open(self.path,"a") as f:
            json.dump(self.data,f,indent=4)
        
        print("JSON file created successfully!")


texts = [
    "This is file handling in python.\n",
    "This is a nice project.\n",
    "File Handling in awesome."
]

csv_files = [
    ["Constituency","Amount_Allocated"],
    ["Soy",9_000_000],
    ["Ugenya",10_000_000],
    ["Ugunja",8_800_000]
]

json_files = {
    "Name":"Elvis Oduor",
    "Age" : 23,
    "Role":"Data Engineer",
    "Salery":1_000_000
}


file_obj_txt = FileHandler(r"C:\Users\elvin\Desktop\Projects\file_handling\data\file_report.txt",texts)
file_obj_csv = FileHandler(r"C:\Users\elvin\Desktop\Projects\file_handling\data\loans.csv",csv_files)
file_obj_json = FileHandler(r"C:\Users\elvin\Desktop\Projects\file_handling\data\details.json",json_files)


file_obj_txt.create_txt_files()
file_obj_csv.create_csv_files()
file_obj_json.create_json_files()