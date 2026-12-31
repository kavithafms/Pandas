import pandas as pd

df=pd.read_csv(r'..\data\data.csv',encoding = "ISO-8859-1")
# print(df)

df.sort_values(by=['Type 1'], inplace=True)
print(df[['Name','Total','Type 1']])
# print(df)


df.sort_values(by=['Type 1'], ascending=False, inplace=True)
print(df[['Name','Total','Type 1']])