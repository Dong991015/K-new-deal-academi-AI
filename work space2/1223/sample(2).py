import pandas as pd

df=pd.DataFrame({'dept':['a','b','a','a','b','a']
              ,'kind':['p1','p2','p2','p2','p2','p2']
              ,'jumsu':[100,200,100,20,30,50]})

result=pd.pivot_table(data=df, index= "dept",  
                   columns="kind" , values="jumsu",
                   aggfunc="mean")
print(result)

"""
 df.groupby(by=['dept','kind'])['jumsu'].mean()
"""