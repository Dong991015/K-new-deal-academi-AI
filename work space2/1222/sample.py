# import pandas as pd
# # df=pd.DataFrame(
# #            {'name':['park', 'kim', 'park', 'park','lee','hong']
# #            ,'age':[100, 90, 95, 100, 80, 80]
# #    })
# #print(df)
# # dupl_data=df.duplicated()


# # print('중복자료는')
# # print(dupl_data)
# # print(df)

# # dupl_data=df.duplicated(subset='name')
# # print(dupl_data)

# # dupl_data3=df.duplicated(subset='name', keep='last')
# # print(dupl_data3)


# # df=pd.DataFrame({'name':[np.nan, np.nan, 'park',np.nan,'hong']
# #            ,'age':[100,np.nan, np.nan, np.nan, 80]
# #    })

# # print(df)

# # df['new_name']=df['name'].fillna('test')
# # print(df)

# # test=df.dropna(subset=['age'])
# # print(test)

# # data=df.drop_duplicates()
# # print(data)

# # print('end')

# df = pd.DataFrame(
#     [[10, 13, 17], [20, 23, 27], [15, 18, 22], [30, 33, 37], [45, 48, 52]],
#     columns=["Col1", "Col2", "Col3"],
#     index=pd.date_range("2020-01-01", "2020-01-05"),
# )
# print(df)

# data_shift=df.shift()
# print(data_shift)
# print(df["Col1"] == df["Col1"].shift())

# print("========================================")

import pandas as pd

df=pd.DataFrame({
   'dept':['A','B','A','A','B']
   ,'name':['hong','kim','lee','park','kim']
   ,'age':[10,20, 10 ,20, 10]
   ,'addr':['서울','서울','광양','포항','경기']
})
# 주소별 나이의 평균
df.groupby(by=['addr'])['age'].mean()

# 주소별 나이의 합계
df.groupby(by=['addr'])[['age','kor','eng']].sum()
# 최소값 : min, 최대값 : max  자료갯수 : count, 합계: sum, 평균: mean
# 중간값 : median

# 부서별, 주소별 나이의 평균
df.groupby(by=['dept','addr'])['age'].mean()


#주소별 나이의 평균, 합계, 최대값, 최소값, 갯수 
# df.gropuby(by='addr')['age'].mean()
# df.gropuby(by='addr')['age'].sum()
# df.gropuby(by='addr')['age'].max()
# df.gropuby(by='addr')['age'].min()
result=df.groupby(by='addr')['age'].agg(['mean','sum','max','min'])
print(result)

# 평균: 나이, 급여는 합계로 급여 최대값   급여 최소값

# print(df)

# result=df.groupby(by=['dept'])['age'].mean()
# print(result)

# result=df.groupby(by='dept')['age'].sum()
# print(result)

result=df.groupby(by='dept')['age'].count()
# print(result)

sort_result=result.sort_values(ascending=True)
print(sort_result)

print("========================================")

# data= df.groupby(by='dept').size()
# print(data)

data=df.groupby(by='dept')[['name','age','addr']].count()
print(data)