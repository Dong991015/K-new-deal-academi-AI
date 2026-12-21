# CSV를 표로 읽기
# read_csv 한줄이면 128건이 표가 된다 - 읽은 다음에는 크기, 열이름, 앞 뒤 몇 행부터 본다.
import pandas as pd

df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig")   # 파일 → 표
# print(df)          # 표 전체 출력
# print(df.info())   # 표 정보 출력
# print(df.columns)  # 열 이름 출력
# print(df.columns.tolist()) # 열 이름 리스트 출력
# print(list(df.columns))    # 열 이름 리스트 출력
# print(df.index)            # 인덱스 출력
# print(df.head(3))          # 앞 3행 출력
# print(df.tail(2))          # 뒤 2행 출력
# print(df.sample(3))        # 랜덤 3행 출력
# print(type(df))               # 표 타입(DataFrame) 출력
# print(type(df["구역"]))       # 열 타입(Series) 출력
# print(df["구역"])             # 열 출력
print("크기:", df.shape)                         # (행, 열)
print("열 이름:", list(df.columns))
print(df[["이벤트ID", "발생시각", "구역", "유형"]].head(3)) # 앞 3행 
print(df[["이벤트ID", "발생시각", "구역", "유형"]].tail(2)) # 뒤 2행