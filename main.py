import sys
from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import GpaAnalyser, CountryAnalyser

def main():
    fm = FileManager('dataset_students.csv')
    if not fm.check_filename():
        sys.exit()
        
    fm.create_output_folder('output_1')

    dl = DataLoader('dataset_students.csv')
    dl.load()
    dl.preview()

    analysers = [GpaAnalyser(dl.students), CountryAnalyser(dl.students)]
    
    print("-" * 30)
    print("Running all analysers:")
    print("-" * 30)
    
    for a in analysers:
        print(a)
        a.analyse()
        a.print_results()


    saver = ResultSaver(analysers[0].result, 'output_1')
    report = Report(analysers[0], saver)
    report.generate()

if __name__ == "__main__":
    main()