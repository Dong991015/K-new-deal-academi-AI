# 여러값을한번에계산하기
# agg에'새열이름= (원래열, 계산)'을쓴다-count는빈칸을빼고세므로열마다다를수있다

import pandas as pd
 
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
table = df.groupby("구역").agg(                  # 새 열 이름 = (원래 열, 계산)
    건수=("이벤트ID", "count"),
    신뢰도_있음=("신뢰도", "count"),
    평균_신뢰도=("신뢰도", "mean"),
    마지막_발생=("시각", "max"),
)
table["평균_신뢰도"] = table["평균_신뢰도"].round(2)
table = table.reset_index()                      # 구역을 이름표에서 열로
print(table.to_string(index=False))