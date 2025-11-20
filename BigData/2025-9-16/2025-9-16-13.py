import csv
csvfile = "BigData/2025-9-16/write_test.csv"
lst1 = [["Python","Cuido van Rossum",1991,".py"],
["Java","James Gosling",1995,".java"],
["C++","Bjarne Stroustrup",1983,".cpp"]]
with open(csvfile, 'w+', newline='') as fp:
    writer = csv.writer(fp)                                 #建立 CSV 檔寫入器
    writer.writerow(["程式語言","開發者","上市年","副檔名"])  #寫入欄位名稱
    for row in lst1:
        writer.writerow(row)                                #逐行寫入資料
