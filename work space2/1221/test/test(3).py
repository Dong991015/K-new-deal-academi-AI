# 표의 건강상태 살펴보기
# info는 빈칸과 자료형, describe는 숫자의 범위-신뢰도 최댓값 91은 이상한 값이다.
import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig")

df.info()                                     # 열마다 채워진 칸 수와 자료형
print()
print(df["작업자번호"].head(3).tolist())        # 원래 파일에는 0055, 0045, 0027
print(df["신뢰도"].head(3).tolist())           # 따옴표가 있다 = 글자

score = pd.to_numeric(df["신뢰도"], errors="coerce")   # # 숫자로, 안 되면 빈칸 
print(score.describe().round(2))

# print(df['신뢰도'].dtypes)
# print(df['신뢰도'])