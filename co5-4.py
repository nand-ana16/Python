#4.	Read specific columns of a CSV file book with fields book number, title, author, price. Display  specific columns, book number, title and price.

import csv
with open("co5.csv",mode="r") as f:
    csvr=csv.reader(f)
    print("The contents of the file are")
    for row in csvr:
        print(row)
                
f.close()
f=open("co5.csv","r")
col=csv.reader(f)
print("The specific columns are:")
for i in col:
    print(i[0],i[1],i[3])
