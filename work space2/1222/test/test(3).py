# 채우기, 빼기, 그대로두기
# 모든열을기준으로빼면128행이69행이된다-꼭필요한열만정해서뺀다

import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
before = len(df)
df["구역"] = df["구역"].fillna("구역 미상")      
clean = df.dropna(subset=["시각"])               
removed = df[df["시각"].isna()]                  
# 채우기 : 모른다고 적는다
# 빼기 : 시각이 빈 행만
# 뺀 행도 따로 남긴다
print("전체", before, "= 남김", len(clean), "+ 뺌", len(removed))
print("모든 열 기준 dropna:", len(df.dropna()), "행")   # 너무 많이 사라진다
print("구역 미상:", (clean["구역"] == "구역 미상").sum(), "건")
print("번호 빈칸:", clean["작업자번호"].isna().sum(), "건은 그대로 둔다")
