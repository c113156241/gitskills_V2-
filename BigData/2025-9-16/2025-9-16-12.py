import csv
csvfile = "BigData/2025-9-16/aa.csv"
with open(csvfile, 'r') as fp:
    reader = csv.reader(fp)
    for row in reader:
        print(','.join(row))
