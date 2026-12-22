# 두가지기준으로묶기
# 구역과유형의조합마다센다-한번도없던조합은0이아니라줄자체가없다

import pandas as pd
 
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
pair = df.groupby(["구역", "유형"]).size()       # 구역과 유형의 조합마다
table = pair.reset_index(name="건수")            # 표로 바꾸고 열 이름 붙이기

print(table)