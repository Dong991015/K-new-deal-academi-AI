# 피벗표로펼치기(선택)
# 세로는구역, 가로는유형-없던조합도0으로나타나고끝에합계가붙는다

import pandas as pd
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
dtype={"작업자번호": str}, parse_dates=["시각"])
table = df.pivot_table(index="구역", columns="유형",       
# 세로, 가로
values="이벤트ID", aggfunc="count", # 칸에 넣을 값, 계산
fill_value=0, margins=True, margins_name="합계")
print(table.to_string())
print("A구역 침범:", table.loc["A구역", "위험구역 침범"])  # 행 이름, 열 이름
print("전체:", table.loc["합계", "합계"])