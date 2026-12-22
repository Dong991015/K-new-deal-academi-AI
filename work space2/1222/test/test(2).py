# 빈칸이어디에얼마나있나
# 번호가빈51건은모두위험구역침범-빈칸에도이유가있다. 찾을때는== 대신isna

import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
print(df.isna().sum())                           
# 열마다 빈칸 수
empty = df[df["작업자번호"].isna()]
print("번호가 빈 기록의 유형")
print(empty["유형"].value_counts())
value = df.loc[df["구역"].isna(), "구역"].iloc[0]
print("빈칸의 값:", value)
print("== 로 비교:", value == value)             
# nan은 자기 자신과도 같지 않다
print("isna로 확인:", pd.isna(value))
