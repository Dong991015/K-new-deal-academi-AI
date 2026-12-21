# loc는 이름표, iloc는 순서
# 거르고 나면 이름표와 순서가 달라진다 - 조건으로 고를 때는 loc[행조건, 열이름]

import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
cols = ["이벤트ID", "구역", "유형"]
gate = df.loc[df["구역"] == "출입구", cols]       
print(gate.head(3))
print("iloc[0] :", gate.iloc[0]["이벤트ID"])      
print("loc[3]  :", gate.loc[3]["이벤트ID"])       
print("loc[0]이 있나:", 0 in gate.index)          
print("iloc[0:2] :", len(df.iloc[0:2]), "행")     
print("loc[0:2]  :", len(df.loc[0:2]), "행")      