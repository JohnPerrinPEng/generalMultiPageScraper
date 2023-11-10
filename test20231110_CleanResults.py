import pandas as pd
from datetime import datetime


df = pd.read_csv('2023-11-10 12-28 - Selenium.csv')

print(str(len(df)))
df = df.drop_duplicates(subset=['Legal Name','Permit Number'], keep=False)
df = df.reset_index(drop=True) 
print(str(len(df)))


for index, row in df.iterrows():
    print(index)
    if str(row['Also doing business as']).__contains__('\n') == True:
        # print(str(row['Also doing business as']).__contains__('\n'))
        values = str(row['Also doing business as']).split('\n')
        for ivalue, value in enumerate(values):
            print(value)
            if ivalue == 0:
                df.loc[index,'Also doing business as'] = values[0]
            else:
                print("Do something else")
                # df_row_copy = df.loc[index]
                df_row_copy = df.iloc[index]
                # df_row_copy = df.loc[index].concat(axis=1)
                # df_row_copy = df[index].copy(deep=True, )
                # df_row_copy['Also doing business as'] = value
                df_row_copy.at['Also doing business as'] = value
                dict = pd.DataFrame([df_row_copy.to_dict()])
                df = pd.concat([df,dict])
                # print(df_row_copy)
current_datetime = datetime.now().strftime("%Y-%m-%d %H-%M")
filename = current_datetime +" - CleanedUp.csv"
df.to_csv(filename, index=False)