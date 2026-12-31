import pandas as pd

# Reading CSV file

df=pd.read_csv(r'..\data\data.csv',encoding = "ISO-8859-1")
# print(df)

# Sorting the dataframe

# df.sort_values(by=['Type 1'], inplace=True)
# print(df[['Name','Total','Type 1']])
# # print(df)

# # Sorting single column

# df.sort_values(by=['Type 1'], inplace=True)
# print(df[['Name','Total','Type 1']])

# # Sorting multiple columns in Asc or Des order

# df.sort_values(['Name','Attack'], ascending=True, inplace=True)
# print(df[['Name','Attack','Total']].head(10))

# # Sorting multiple columns with both Asc and desc together

# df.sort_values(['Name','Attack','Total'],ascending=[1,0,1],inplace=True)
# print(df[['Name','Attack','Total']])

# df.sort_values(['Name','Attack','Total'],ascending=[0,1,0],inplace=True)
# print(df[['Name','Attack','Total']])

# Adding columns and creating new column--Changing the dataframe

# df['Newtotal'] = df['Defense'] + df['Speed']
# print(df[['Defense','Speed','Newtotal']])
# df.to_csv(r'..\data\Changemodified.csv',index=False)

# INserting the column in specific index

# df.insert(2,"SagarTotal",df['Defense'] + df['Speed'])

# df.to_csv(r'..\data\Changemodified.csv',index=False)

# Changing frame into excel

# df['Newtotal'] = df['Defense'] + df['Speed']
# print(df[['Defense','Speed','Newtotal']])
# df.to_excel(r'..\data\Changemodified.xlsx',index=False)

# Chaging data frame using index

# df['Newtotal'] = df.iloc[:,5:11].sum(axis = 1)
# print("====>",df['Newtotal'].head(5))
# df['Newtotal'] = df.iloc[:,5:11].sum(axis = 0)
# print("====>",df['Newtotal'].head(5))

# iloc = extracting the rows based on index number
# loc = extracting the rows based on some data in rows..

