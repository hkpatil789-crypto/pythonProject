import openpyxl

workbook = openpyxl.load_workbook("./TestCases/demo.xlsx")

# sheet = workbook["Sheet1"]
sheet = workbook.active

for row in sheet.iter_rows(values_only=True):
    print(row)
    
workbook.close()