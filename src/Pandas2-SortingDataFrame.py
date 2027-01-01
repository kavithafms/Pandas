import pandas as pd
import re

# Reading CSV file

# df=pd.read_csv(r'..\data\data.csv',encoding = "ISO-8859-1")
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

def filter_df():

    # filtering using in single line with multiple filter location

    # newdf = df.loc[(df['Type 1'] == "Fire")  & (df['Type 2'] == "Flying") & (df['HP'] > 80)]
    # print(newdf)

    # newdf = df.loc[(df['Type 1'] == 'Ground') & (df['Legendary'] == True) & (df['Attack'] < 150)]
    # print(newdf)
    # newdf.reset_index(drop=True, inplace=True)
    # print(newdf)

    # Filter the date with some specific string

    # venuedf = df.loc[(df['Name'].str.contains('Venusaur'))]
    # venuedf.reset_index(drop=True, inplace=True)
    # print(venuedf)

    # Above str.contains is case sensitive so will ignore if Venusaur = VENUSAUR
    # so, to get the all value we need to use the regular expression to ignore the cases.We need to import re as well
    # venuedf = df.loc[(df['Name'].str.contains('Venusaur', regex=True, flags = re.I))]
    # venuedf.reset_index(drop = True, inplace=True)
    # print(venuedf)

    # How to chnage the values in excel
    # df.loc[df['Type 2'] == 'Ice', "Type 2"] = "Ice Cream"
    # print(df)

    # Changing multiple columns 

    # df.loc[df['Total'] > 750, ['Generation' , 'Legendary']] = ['Santhosh', 'Uday']
    # print(df.loc[df['Total'] > 500])
    # df.to_csv(r'modified.csv') # if you want to write in same file just give the same file name so that it will override it.
    # #but remember you cannot revert it

    # Groupby the excel using
    # df.read_excel(r'departments.xlsx')
    # print(df)
    # newdf = df.groupby(['Department']).mean(numeric_only=True)
    # print(newdf)
    # Summation of values in Type 1 column.Remember this sum will also merge the string values
    # df=pd.read_excel(r'..\data\departments.xlsx')
    # newdf=df.groupby(['Salary']).sum()
    # print(newdf)
    # newdf=df.groupby(['Salary'], as_index=False).sum()
    # print(newdf['Salary'])
    # couting the valeus after grouped
    df=pd.read_csv(r'..\data\data.csv', encoding = "ISO-8859-1")
    newdf = df.groupby(['Type 1']).count()['Name']
    print(newdf)

filter_df()

