import json
import os
class ResultSaver:
    def __init__(self, result, output_folder):
        self.result = result
        self.output_folder = output_folder

    def save_json(self):
        print("Saving result to JSON file ...")
        try:
            filename = os.path.join(self.output_folder, "result.json")
            with open(filename, mode = 'w', encoding = 'utf-8') as f:
                json.dump(self.result, f, indent=4)
            print("Result saved successfully.\n")
        except IOError as e:
            print(f"Error: Could not write to file '{self.filename}'. {e}\n")