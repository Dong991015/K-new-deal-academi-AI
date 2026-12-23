# 종합 실습 ④. 인원 대비 발생률과 피벗 표  # 이번 실습 제목을 적어, 10명당 건수와 구역·시간대 피벗 표를 만드는 파일임을 표시한다
# 목표: 구역 정보를 결합해 10명당 건수로 순위를 다시 매기고, 구역·시간대 피벗 표를 색 지도로 나타낸다  # 문제의 목표를 적어, 발생률 순위와 히트맵 저장을 모두 해야 함을 기억한다

import os  # 폴더를 만들고 저장 경로를 이으려고 os를 불러온다
import pandas as pd  # 표를 읽고 결합·피벗하려고 pandas를 pd라는 짧은 이름으로 불러온다
import plotly.express as px  # 피벗 표를 색 지도로 그리려고 plotly.express를 px라는 짧은 이름으로 불러온다

df = pd.read_csv("data/events.csv", encoding="utf-8-sig",  # 주어진 이벤트 표를 읽고, 한글이 깨지지 않게 한다
                 dtype={"작업자번호": str}, parse_dates=["시각"])  # 작업자번호 앞의 0이 사라지지 않게 글자로 읽고, 시각을 날짜·시간으로 읽는다
FOLDER = os.path.join("safety_note", "day17")  # 히트맵을 저장할 폴더 위치를 만든다
os.makedirs(FOLDER, exist_ok=True)  # 폴더가 없으면 만들고, 이미 있으면 그대로 둔다
info = pd.read_csv("data/zone_info.csv", encoding="utf-8-sig")  # 구역, 작업, 인원  # 구역마다 작업 이름과 인원이 적힌 표를 읽는다

count = df.groupby("구역").size().reset_index(name="건수")  # 구역마다 이벤트 건수를 세고, 구역을 다시 열로 꺼내 결합할 표를 만든다
table = count.merge(info, on="구역", how="left")  # how='left'로 건수 표의 구역을 모두 남겨, 인원 정보가 없는 구역도 지우지 않는다
table["건수 순위"] = table["건수"].rank(ascending=False).astype(int)  # rank로 건수가 많은 구역을 1위로 매기고, 정수로 바꿔 1, 2처럼 보이게 한다
table["10명당"] = (table["건수"] / table["인원"] * 10).round(1)  # 건수를 인원으로 나눈 뒤 10을 곱해, 인원이 다른 구역을 같은 기준으로 비교한다
ok = table.loc[~table["인원"].isna()].sort_values("10명당", ascending=False)  # isna로 인원이 있는 구역만 남기고, 10명당 건수가 높은 순서로 정렬한다
print(ok[["구역", "작업", "인원", "건수", "건수 순위", "10명당"]].to_string(index=False))  # 출력 예와 같은 열 순서로, 행 번호 없이 발생률 표를 보여 준다
print("인원 정보 없음:", table.loc[table["인원"].isna(), "구역"].tolist())  # 결합 뒤 인원이 빈 구역을 찾아, 이벤트는 있지만 인원 표에 없는 구역을 보여 준다
print("이벤트 없음:", info.loc[~info["구역"].isin(count["구역"]), "구역"].tolist())  # 인원 표에만 있고 이벤트 구역에는 없는 이름을 찾아, 발생이 없는 구역을 보여 준다

start = df["시각"].dt.hour // 4 * 4  # 힌트의 시 // 4 * 4로 0, 4, 8처럼 4시간 묶음의 시작 시를 만든다
df["시간대"] = start.map(lambda h: f"{h:02d}~{h+3:02d}시")  # 시작 시를 00~03시처럼 바꿔, 피벗 표의 가로 칸 이름으로 쓴다
slots = ["00~03시", "04~07시", "08~11시", "12~15시", "16~19시", "20~23시"]  # 시간대 순서를 고정해, 피벗 표 열이 시계 순서대로 나오게 한다
pivot = df.pivot_table(index="구역", columns="시간대", values="이벤트ID", aggfunc="count", fill_value=0)  # 세로는 구역, 가로는 시간대로 펼치고, 없던 조합은 fill_value=0으로 채운다
pivot = pivot.reindex(columns=slots, fill_value=0)  # 시간대 열을 정해 둔 순서로 다시 맞춰, 00~03시부터 20~23시까지 보이게 한다
print(pivot.to_string())  # 구역·시간대 피벗 표를 출력 예처럼 보여 준다

path = os.path.join(FOLDER, "heatmap.html")  # 저장 폴더와 파일 이름을 이어, heatmap.html의 저장 위치를 만든다
fig = px.imshow(pivot, text_auto=True)  # px.imshow로 피벗 표를 색 지도로 그리고, text_auto로 칸마다 건수를 적는다
fig.write_html(path)  # write_html로 색 지도를 html 파일로 저장한다
print("피벗 합계:", int(pivot.values.sum()), "/ 저장:", os.path.exists(path))  # 피벗 합계가 전체 건수와 같은지, 파일이 저장됐는지 한 줄로 보여 준다
print("정리: A구역은 인원이 많아 건수도 많다. 인원으로 나누면 C구역이 가장 높다.")  # 건수 1위와 10명당 1위가 다른 이유를, 인원 차이로 한 줄 정리한다

print("==========================================")

# 교수님 정답코드
import os
import pandas as pd
import plotly.express as px
# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)
info = pd.read_csv("data/zone_info.csv", encoding="utf-8-sig")       # 구역, 작업, 인원
count = df.groupby("구역").size().reset_index(name="건수")
table = count.merge(info, on="구역", how="left")       # 왼쪽(건수)을 모두 남긴다
table["10명당"] = (table["건수"] / table["인원"] * 10).round(1)
table["건수 순위"] = table["건수"].rank(ascending=False).astype(int)
known = table[table["인원"].notna()].sort_values("10명당", ascending=False)
print(known[["구역", "작업", "인원", "건수", "건수 순위", "10명당"]].to_string(index=False))
print("인원 정보 없음:", table.loc[table["인원"].isna(), "구역"].tolist())
print("이벤트 없음:", info.loc[~info["구역"].isin(count["구역"]), "구역"].tolist())

start = df["시각"].dt.hour // 4 * 4                    # 0, 4, 8, ... 20
df["시간대"] = start.map(lambda h: f"{h:02d}~{h + 3:02d}시")
pivot = df.pivot_table(index="구역", columns="시간대", values="이벤트ID", aggfunc="count", fill_value=0)
print(pivot.to_string())
fig = px.imshow(pivot, text_auto=True, color_continuous_scale="Blues", title="구역·시간대별 이벤트 건수")
path = os.path.join(FOLDER, "heatmap.html")
fig.write_html(path)
print("피벗 합계:", int(pivot.to_numpy().sum()), "/ 저장:", os.path.exists(path))
print("정리: A구역은 인원이 많아 건수도 많다. 인원으로 나누면 C구역이 가장 높다.")