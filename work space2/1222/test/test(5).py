# 통계분석과시각화
# # 구역별로묶어서세기
# groupby는같은값끼리묶고size는묶음마다개수를센다-합계가전체행수와같아야한다

import pandas as pd
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
dtype={"작업자번호": str}, parse_dates=["시각"])   # 이벤트 기록 읽기
count = df.groupby("구역").size()               
# 구역이 같은 행끼리 묶어 개수 세기
print(count)
print("합계:", count.sum(), "/ 전체 행:", len(df))
ranked = count.sort_values(ascending=False)      
# 많은 순서로
print("가장 많은 구역:", ranked.index[0], ranked.iloc[0], "건")

print("========================================")