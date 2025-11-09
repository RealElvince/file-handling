import os

class FileHandler:
    def __init__(self,path,data):
        self.path = path
        self.data = data
        os.makedirs(os.path.dirname(self.path),exist_ok=True)