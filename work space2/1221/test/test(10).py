# 시각에서 필요한 것만 꺼내기
# 날짜·시간으로 바꾸면 시, 날짜를 꺼내고 기간으로 고를 수 있다 - 끝은 다음 날 0시보다 작게

import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
df = df[df["시각"].notna()].copy()               
# 시각이 있는 행만
df["날짜"] = df["시각"].dt.strftime("%m-%d")     
df["시"] = df["시각"].dt.hour                   
# 원하는 모양의 글자로
 # 0~23 숫자
print(df[["이벤트ID", "시각", "날짜", "시"]].head(3))
print("첫 기록:", df["시각"].min())
print("마지막 기록:", df["시각"].max())
start, end = pd.Timestamp("2026-11-05"), pd.Timestamp("2026-11-06")
day = df[(df["시각"] >= start) & (df["시각"] < end)]     
print("11월 5일:", len(day), "건")

print("--------------------------------")

data_null=(df['시각'].isna()).count()
data_notnull=(df['시각'].notna()).count()

print(data_null)
print(data_notnull)
total_data=df['시각'].count()
print(total_data)

#print(df['시각'].isna()) #null 이니
print(df['시각'].notna()) #null이 아니니
print(df['시각'].isna().sum())
print(df['시각'].notna().sum())

data=df[df['시각'].notna()]
print(data.head(2))

data2=df[df['시각'].isnull()]
print(data2)

