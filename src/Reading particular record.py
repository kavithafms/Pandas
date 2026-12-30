import pandas as pd
import re

df = pd.read_csv(r'..\data\Linegraph.csv',encoding = "ISO-8859-1")
# df = pd.read_excel(r'Linegraph.xlsx')
# print(df)
# res = df.shape
# print("Total rows * total columns = ", res)
# print("Total rows = ", res[0])
# print("Total columns = ", res[1])

def row_count(df):
    rowcount = 0
    for index,row in df.iterrows():
        # print(index, "======>", row)  
        if(row['Percentage'] >= 30 and row['Percentage'] < 150):
            # print(index , "====>", row)
            rowcount = rowcount + 1
    print("Total number of matched rows = ", rowcount)

    for index,row in df.iterrows():
        if(row['Percentage']>=40 and row['Percentage'] < 150):
            # print(index, row)
            rowcount = rowcount + 1
    print("Total number of macthed rows = ", rowcount)
row_count(df)

print("Printing First few rows ", df.head(5) )
print("Printing Last few columns ", df.tail(5) )
print("print all column names ", df.columns)
print("print all column names with datatype details in output ", df.columns.tolist())
print("printing single columns ", df['Semister'])
print("printing few rows from column Semister ", df['Semister'][0:10])
print("printing few rows from column Semister from last \n", df['Semister'][-10:])
print("printing multiple columns ", df[['Semister','Percentage','JMRNames']])
print("printing few rows from multiple columns ", df[['Semister','Percentage']][0:10])
print("Printing particular row record\n", df.iloc[9])
print("printing particular records i.e particular row might be from between\n", df.iloc[5:11])
print("printing particular record but with few columns\n ", df.iloc[4:8,[0,2]])
print("priting particular records using df.loc instaed of if condition \n", df.loc[df['JMRNames'] == 'Shiava5'])

"""
Slicing concepts:

Slicing uses square brackets with colons: [start : stop : step]
• start: The index where the slice begins (inclusive). Defaults to 0 if left blank.
• stop: The index where the slice ends (exclusive—Python stops right before this index).
• step: How many items to skip between each pick. Defaults to 1 if left blank.

numbers = [10, 20, 30, 40, 50, 60]

numbers[1:4]    # [20, 30, 40] -> starts at index 1, stops before index 4
numbers[:3]     # [10, 20, 30] -> from the beginning up to index 3
numbers[3:]     # [40, 50, 60] -> from index 3 to the very end
numbers[::2]    # [10, 30, 50] -> every 2nd item
numbers[-2:]    # [50, 60]     -> last 2 items using negative indexing

"""
