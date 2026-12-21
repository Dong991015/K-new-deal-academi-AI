# 글자를 날짜·시간으로
# 바꾸지 못한 값은 NaT가 된다 - 기본설정은 모양이 다른 정상 시각 6건까지 버린다

import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
print("바꾸기 전 빈칸:", df["발생시각"].isna().sum())

one = pd.to_datetime(df["발생시각"], errors="coerce")                     # 첫 줄 모양만 인정
mixed = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")   # 줄마다 판단
print("기본:", one.isna().sum(), "건이 NaT")
print("mixed:", mixed.isna().sum(), "건이 NaT")

df["시각"] = mixed                               # 원본 열은 남기고 새 열에

print(df.loc[df["시각"].isna(), ["이벤트ID", "발생시각", "시각"]])