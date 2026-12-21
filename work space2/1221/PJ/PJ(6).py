import pandas as pd  # pandas를 불러와 표 데이터를 다루기 위해 pd라는 짧은 이름으로 사용한다

df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig")  # CSV 파일을 읽어 표(df)로 만든다. utf-8-sig는 한글이 깨지지 않게 한다

df["신뢰도"] = pd.to_numeric(df["신뢰도"], errors="coerce")  # 신뢰도 열을 숫자로 바꾼다. "미측정"처럼 숫자가 아닌 값은 빈칸(NaN)으로 둔다

print("평균:", df["신뢰도"].mean())  # 신뢰도의 평균(mean)을 계산해 출력한다. 빈칸은 빼고 계산한다
print("중앙값:", df["신뢰도"].median())  # 신뢰도의 중앙값(median)을 계산해 출력한다. 가운데 값이라 큰 이상치의 영향을 덜 받는다

print(df["신뢰도"].describe())  # 개수, 평균, 표준편차, 최솟값, 사분위수, 최댓값을 한 번에 보여 전체 분포를 파악한다

import numpy as np

q1= score.quantile(0.25)
q2=score.quantile(0.5)
q3=score.quantile(0.75)
print(q1, q2, q3)

IQR= q3-q1
print(q1, q2, q3)
lower=q1- 1.5*IQR
upper=q3+1.5*IQR
print(lower, upper)