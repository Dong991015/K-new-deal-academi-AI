import pandas as pd  # 표를 읽고 날짜·시간을 나누려고 pandas를 pd라는 짧은 이름으로 불러온다

df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # CSV를 표로 읽고, 한글이 깨지지 않게 하며, 0044처럼 앞의 0이 사라지지 않게 작업자번호를 글자로 읽는다

df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 2026-11-02와 2026/11/02처럼 모양이 다른 발생시각을 날짜·시간으로 바꾸고, 확인중처럼 못 바꾼 값은 빈칸(NaT)으로 둔다

df["년도"] = df["시각"].dt.year.astype("Int64")  # dt.year는 시각에서 연도만 꺼내고, Int64는 빈 시각이 있어도 2026처럼 정수로 보이게 한다
df["월"] = df["시각"].dt.month.astype("Int64")  # dt.month는 시각에서 월(1~12)만 꺼내고, Int64는 11.0이 아니라 11로 보이게 한다
df["일"] = df["시각"].dt.day.astype("Int64")  # dt.day는 시각에서 일(1~31)만 꺼내고, Int64는 2.0이 아니라 2로 보이게 한다
df["시간"] = df["시각"].dt.hour.astype("Int64")  # dt.hour는 시각에서 시(0~23)만 꺼내고, Int64는 6.0이 아니라 6으로 보이게 한다

picked = df[df["작업자번호"].isin(["0044", "0055"])]  # isin은 작업자번호가 0044이거나 0055인 행만 True로 남겨, 두 작업자의 기록만 고른다

print(picked[["작업자번호", "월", "일", "시간", "유형"]].to_string(index=False))  # 고른 기록에서 작업자번호, 월, 일, 시간, 작업유형(유형)만 행 번호 없이 출력한다
print("--------------------------------")
