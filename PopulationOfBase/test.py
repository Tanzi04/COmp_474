import csv

import csv

# Open the CSV file and read data, skipping the first row
with open('C:/Users/savva/Documents/GitHub/COMP_474_Roboprof/Sample Student Data/Student_Samples.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    next(reader)  # Skip the header row
    for row in reader:
        print(row)

