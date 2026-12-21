# 조건에 맞는 행만 고르기
# 조건을 쓰면 행마다 True·False가 생기고, 그것을 표에 넣으면 True인 행만 남는다.
import pandas as pd
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
gate = df["구역"] == "출입구"                    # 행마다 True / False
print(gate.head(4).tolist())
print("출입구:", gate.sum(), "건")             
helmet = df["유형"] == "안전모 미착용"
both = df[gate & helmet]                       
either = df[gate | helmet]                     
print("둘 다:", len(both), "/ 하나라도:", len(either))
print(both[["이벤트ID", "구역", "유형"]])
zones = df["구역"].isin(["B구역", "C구역"])      
print("B 또는 C:", zones.sum(), "건")        # 여러 값 중 하나