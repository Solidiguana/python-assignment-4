import os
class FileManager():
    def __init__(self, filename):
        self.filename = filename
    
    def check_filename(self):
        print("checking file ...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}\n")
            return True
        else:
            print(f"Error: File '{self.filename}' not found.\n")
            return False
    
    def create_output_folder(self, folder='output_1'):
        print("Checking output folder ...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Folder '{folder}' created successfully.\n")
        else:
            print(f"Folder '{folder}' already exists.\n")