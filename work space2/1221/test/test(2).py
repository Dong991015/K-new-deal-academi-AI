# Series와 DataFrame
# 대괄호 한 겹이면 열하나(Series), 두겹이면 작은표(DataFrame)가 나온다.
import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig")

# print(type(df['구역']), df['구역'].shape)
# print(type(df[['구역', '유형']]), df[['구역', '유형']].shape)

# print(df['이벤트ID'][1])
# print(df['이벤트ID'].head(3))
# print('-----------------')
# print(df['이벤트ID'][1])

