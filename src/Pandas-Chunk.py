import pandas as pd

def large_dataset():

    # df=pd.read_csv(r'..\data\modified.csv')
    # chunkpuram = int(df.shape[0] / 10)
    # print("=====>", chunkpuram)
    # # print(df)
    # rows = int(df.shape[0])
    # if (rows % 10 != 0):
    #     chunkpuram +=1
    # print("====>", chunkpuram)

    # count = 0
    # for df in pd.read_csv('..\data\modified.csv',chunksize = chunkpuram):
    #     count+=1
    #     filename = "file" + str(count) + '.csv'
    #     print(filename)
    #     print("\n chink DF ")
    #     print(df)
    #     df.to_csv(filename)

    # df=pd.read_json(r'..\data\pokemon_sample.json')
    # print(df['name'])

    df=pd.read_csv(r'..\data\modified - null.csv')
    # print(df)
    # new_df=df.dropna()
    # df.dropna(inplace=True)
    # print(new_df)
    # df.to_csv(r'cleandeddata.csv',index=False)
    new_df=df.fillna(99)
    print(new_df)



large_dataset()