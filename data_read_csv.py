import csv

file = open("demo.csv","r")

# data = csv.DictReader(file)

# for text in data:
#     print(text["name"])
#     print(text["age"])
#     print(text["city"])
#     print()
    
data1 = csv.reader(file)

for dict in data1:
    print(dict)