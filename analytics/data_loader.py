import csv
class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []
    
    def load(self):
        print("loading data ...")
        try:
            with open(self.filename, encoding = "utf-8") as f:
                self.students = list(csv.DictReader(f))
                print(f"Loaded {len(self.students)} students.\n")
                return self.students
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.\n")
            return self.students
    
    def preview(self, n=5):
        print(f"Previewing first {n} students:\n")
        print("=" * 30)
        for i in range(n):
            s = self.students[i]
            print(s["student_id"], s["age"], s["gender"], s["country"], f"GPA: {s['GPA']}", sep=" | ")
        print("=" * 30)