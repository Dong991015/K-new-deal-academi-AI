import pandas as pd  # 표 데이터를 읽고 걸러 내기 위해 pandas를 pd라는 짧은 이름으로 불러온다

wrong = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig")  # 그냥 읽으면 작업자번호 앞의 0이 사라져 0025가 25.0이 된다
right = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 이 열은 글자로 읽어 0025, 0040처럼 앞의 0을 지킨다

picked = right[(right["작업자번호"] == "0025") | (right["작업자번호"] == "0040")]  # 글자로 읽은 표에서 작업자번호가 0025이거나 0040인 행만 남긴다
result = picked[["이벤트ID", "발생시각", "구역", "작업자번호"]]  # 문제에서 요청한 네 열만 골라 작은 표로 만든다

print(result)  # 걸러 낸 이벤트ID, 발생시각, 구역, 작업자번호를 화면에 출력한다

cond1=(right['작업자번호']=='0025')
cond2=(right['작업자번호']=='0040')
result=right[cond1| cond2][['이벤트ID','발생시각','구역','작업자번호']]
print(result)

