import pandas as pd
import re

# df = pd.read_csv(r'Linegraph.csv',encoding = "ISO-8859-1")
df = pd.read_excel(r'Linegraph.xlsx')
print(df)
res = df.shape
print("Total rows * total columns = ", res)
print("Total rows = ", res[0])
print("Total columns = ", res[1])