# 날짜별로세기
# 주말도0건으로나타난다-무엇으로나누느냐에따라하루평균이9.8건도11.7건도된다

import pandas as pd
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
dtype={"작업자번호": str}, parse_dates=["시각"])
day = df.groupby(df["시각"].dt.normalize()).size()         
# 시각을 그날 0시로 맞춰 묶기
days = pd.date_range("2026-11-02", "2026-11-13")           
full = day.reindex(days, fill_value=0)
names = ["월", "화", "수", "목", "금", "토", "일"]
for d, n in full.items():                                  
# 빠짐없는 날짜 목록
# 이름표와 값을 함께
    print(d.strftime("%m-%d"), names[d.dayofweek], "■" * n, n)
print("하루 평균(전체 날짜):", round(full.mean(), 1))
print("하루 평균(기록이 있는 날):", round(day.mean(), 1))