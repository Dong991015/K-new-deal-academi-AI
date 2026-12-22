# 처리내역남기기
# 무엇을, 어떻게, 몇행, 왜-네가지를남기면나중에숫자가달라진이유를설명할수있다

import os
import pandas as pd
 
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
log = []                                         # 처리 내역을 모을 리스트
 
before = len(df)
df["구역"] = df["구역"].str.replace(" ", "").str.upper()
df = df.drop_duplicates()
log.append({"항목": "중복 행", "처리": "처음 것만 남김",
            "행 수": before - len(df), "근거": "ID와 모든 값이 같은 재전송 기록"})
 
print(log)

# count = int(df["구역"].isna().sum())
# df["구역"] = df["구역"].fillna("구역 미상")
# log.append({"항목": "구역 빈칸", "처리": "구역 미상으로 표시",
#             "행 수": count, "근거": "발생 사실은 확실하므로 건수에 남김"})

# table = pd.DataFrame(log)                        # 딕셔너리 리스트 → 표
# print(table[["항목", "처리", "행 수"]])
# os.makedirs("out", exist_ok=True)
# table.to_csv("out/clean_log.csv", index=False, encoding="utf-8-sig")
# print("다시 읽기:", pd.read_csv("out/clean_log.csv", encoding="utf-8-sig").shape)

