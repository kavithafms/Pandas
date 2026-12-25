import pandas as pd
import re

df = pd.read_csv(r'Linegraph.csv',encoding = "ISO-8859-1")
# df = pd.read_excel(r'Linegraph.xlsx')
print(df)
res = df.shape
print("Total rows * total columns = ", res)
print("Total rows = ", res[0])
print("Total columns = ", res[1])

def row_count(df):
    rowcount = 0
    for index,row in df.iterrows():
        # print(index, "======>", row)  
        if(row['Percentage'] >= 30 and row['Percentage'] < 150):
            print(index , "====>", row)
            rowcount = rowcount + 1
    print("Total number of matched rows = ", rowcount)
row_count(df)
