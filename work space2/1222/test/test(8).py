# 빈칸은묶을때사라진다
# 구역이빈2건이말없이빠져40건이38건이됐다-묶은뒤에는합계부터확인한다

import pandas as pd
 
df = pd.read_csv("data/access_log.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
normal = df.groupby("구역").size()               # 기본 : 빈칸은 뺀다
full = df.groupby("구역", dropna=False).size()   # 빈칸도 한 묶음으로
 
print("전체 행:", len(df))
print("기본 합계:", normal.sum())
print("빈칸 포함 합계:", full.sum())
print(full)