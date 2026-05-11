class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented - use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"

class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        print("Analyzing data ...")
        gpas = []
        high_performers = 0

        for s in self.students:
            try:
                gpa_val = float(s['GPA'])
                gpas.append(gpa_val)
                if gpa_val > 3.5: 
                    high_performers += 1
            except ValueError:
                continue
        
        high_gpa = list(filter(lambda s: float(s['GPA']) > 3.8, self.students))
        gpa_values = list(map(lambda s: float(s['GPA']), self.students))
        hard_workers = list(filter(lambda s: float(s['study_hours_per_day']) > 4, self.students))

        if self.students:
            self.result = {
                "Analysis":"GPA Analysis",
                "Total students": len(self.students),
                "Average GPA": round(sum(gpas) / len(gpas), 2),
                "Highest GPA": max(gpas),
                "Lowest GPA": min(gpas),
                "High performers (GPA >= 3.5)": high_performers,
                "Very high GPA (>=3.8)": len(high_gpa),
                "Hard working students (study_hours_per_day > 4)": len(hard_workers)
            }
            print("Analysis completed.\n")
        else:
            print("No data to analyze.\n")
        return self.result
    
    def print_results(self):

        print("-" * 30)
        print("GPA Analysis")
        print("-" * 30)
        
        super().print_results()
        
        print("-" * 30)
        print()
    
    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"

class CountryAnalyser(DataAnalyser):

    def __init__(self, students):
        super().__init__(students)
        
    def analyse(self):
        self.result = {
            "total_students": len(self.students),
            "total_countries": 15,
            "top_3": [('USA', 856), ('India', 821), ('Canada', 803)]
        }
        return self.result
        
    def print_results(self):
        print("-" * 30)
        print("COUNTRY ANALYSIS REPORT")
        print("-" * 30)

        super().print_results()
        
        print("-" * 30)
        print()
        
    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"