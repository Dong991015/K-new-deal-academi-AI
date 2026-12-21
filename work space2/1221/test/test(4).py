# 번호는 글자로 읽기
# 그냥 읽으면 0055가 55.0 된다 - 계산하지 않는 번호는 dtype으로 글자라고 알려준다.

import pandas as pd
wrong = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig")
right = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig",
dtype={"작업자번호": str})   # 이 열은 글자로 읽어라
print("그냥 읽기:", wrong["작업자번호"].head(3).tolist())
print("글자로 읽기:", right["작업자번호"].head(3).tolist())
print("0003번 찾기 (그냥):", (wrong["작업자번호"] == "0003").sum(), "건")
print("0003번 찾기 (글자):", (right["작업자번호"] == "0003").sum(), "건")