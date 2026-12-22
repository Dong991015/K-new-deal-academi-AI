# 흔들린표기통일하기
# 구역네곳이열가지로적혀있었다-str을붙이면열전체의글자를한번에고친다

import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})


print(df['구역'].unique().tolist())

print("정리 전:", df["구역"].nunique(), "종류", df["구역"].dropna().unique().tolist())

# data=df['구역'].str.replace()


zone = df["구역"].str.replace(" ", "")           # 빈칸을 모두 지우기
zone = zone.str.upper()                          # a → A
print("정리 후:", zone.nunique(), "종류", zone.dropna().unique().tolist())
changed = (df["구역"] != zone) & df["구역"].notna()
print("바뀐 행:", changed.sum())
df["구역"] = zone
print(df["구역"].value_counts())