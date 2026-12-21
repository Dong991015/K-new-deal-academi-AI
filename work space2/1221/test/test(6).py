import pandas as pd

df=pd.DataFrame(data=[[1,'hong',10],
              [2, 'park',25]
              ,[3, 'kim',20]
              ,[4, 'park',20]
              ,[5, 'kim',20]
              ,[6, 'lee',20]]
              , index=['a1','a2','a3','a4','a5','a6'] 
              , columns=['no','name','age'])

print(df)

print(df[['name','age']])

print(df.loc['a1'])