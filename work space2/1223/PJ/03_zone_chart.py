# 슬라이드 20. 실습 - 구역별 막대그래프 (학생용)
#
# ■ 문제  구역별 건수를 막대그래프로 그려 저장하고, 그래프에 들어간 값이 표와 같은지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - groupby, size, reset_index, sort_values
#   - px.bar(text, title), update_layout, update_traces
#   - fig.write_html, fig.data
#
# ■ 할 일
#   ① 구역별 건수 표를 많은 순서로 만들기
#   ② 막대 위에 건수를 표시하고 축 제목에 단위 쓰기
#   ③ 가장 많은 구역과 비율이 들어간 제목을 코드로 만들기
#   ④ 1위 막대만 주황, 나머지는 회색으로 칠하기
#   ⑤ zone_bar.html로 저장하고 막대 높이의 합이 전체 건수와 같은지 출력
#
# ■ 출력 예
#   제목: A구역이 전체의 44%로 가장 많다
#   막대: {'A구역': 52, 'B구역': 31, 'C구역': 18, '출입구': 12, '구역 미상': 4}
#   합계 확인: True 117
#   저장: True
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
import pandas as pd
import plotly.express as px

# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)

# ① 구역별 건수 표를 많은 순서로 만들기
table = df.groupby("구역").size().reset_index(name="건수")  # groupby와 size로 구역마다 건수를 세고, reset_index로 구역을 다시 열로 꺼낸다
table = table.sort_values("건수", ascending=False)  # sort_values로 건수가 많은 구역이 앞에 오게 내림차순 정렬한다

# ③ 가장 많은 구역과 비율이 들어간 제목을 코드로 만들기
top_zone = table.iloc[0]["구역"]  # 정렬된 표의 첫 줄이 가장 많은 구역이므로, 그 이름을 제목에 쓴다
top_pct = round(table.iloc[0]["건수"] / len(df) * 100)  # 1위 건수를 전체 건수로 나누고 100을 곱한 뒤 반올림해 44%처럼 만든다
title = f"{top_zone}이 전체의 {top_pct}%로 가장 많다"  # 가장 많은 구역과 비율을 넣어, 출력 예와 같은 제목 문장을 코드로 만든다

# ② 막대 위에 건수를 표시하고 축 제목에 단위 쓰기
fig = px.bar(table, x="구역", y="건수", text="건수", title=title)  # px.bar로 구역별 막대를 그리고, text로 막대에 건수 숫자를 붙인다
fig.update_traces(textposition="outside", cliponaxis=False)  # update_traces로 숫자를 막대 위에 두고, 위쪽 숫자가 잘리지 않게 한다
fig.update_layout(xaxis_title="구역", yaxis_title="건수 (건)")  # update_layout으로 가로축·세로축 제목을 쓰고, 세로축에 단위 (건)을 넣는다

# ④ 1위 막대만 주황, 나머지는 회색으로 칠하기
colors = ["gray"] * len(table)  # 막대 개수만큼 회색을 먼저 준비해, 기본 색을 회색으로 맞춘다
colors[0] = "orange"  # 정렬 후 첫 막대가 1위이므로, 그 막대만 주황으로 바꾼다
fig.update_traces(marker_color=colors)  # update_traces로 막대마다 준비한 색을 칠한다

# ⑤ zone_bar.html로 저장하고 막대 높이의 합이 전체 건수와 같은지 출력
path = os.path.join(FOLDER, "zone_bar.html")  # 저장 폴더와 파일 이름을 이어, zone_bar.html의 저장 위치를 만든다
fig.write_html(path)  # write_html로 그래프를 html 파일로 저장한다
bars = {name: int(value) for name, value in zip(fig.data[0].x, fig.data[0].y)}  # fig.data에서 막대 이름과 높이를 꺼내, 출력 예처럼 사전으로 만든다
print("제목:", title)  # 코드로 만든 제목을 출력해, 그래프 제목과 같은지 확인한다
print("막대:", bars)  # 그래프에 실제로 들어간 구역과 건수를 출력한다
print("합계 확인:", int(sum(fig.data[0].y)) == len(df), len(df))  # 막대 높이의 합이 전체 건수와 같으면 True, 옆에 전체 건수 117을 함께 보여 준다
print("저장:", os.path.exists(path))  # 저장한 html 파일이 있으면 True를 출력한다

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

table = df.groupby("구역").size().reset_index(name="건수")
table = table.sort_values("건수", ascending=False)     # 많은 순서
top = table.iloc[0]                                    # 1위 구역
rate = round(top["건수"] / len(df) * 100)
title = f"{top['구역']}이 전체의 {rate}%로 가장 많다"  # 결론을 제목으로

fig = px.bar(table, x="구역", y="건수", text="건수", title=title)
colors = ["#F2992E" if z == top["구역"] else "#B8BDC9" for z in table["구역"]]
fig.update_traces(marker_color=colors, textposition="outside", cliponaxis=False)   # 색, 숫자 위치
fig.update_layout(yaxis_title="건수 (건)", xaxis_title="", font_size=16)
path = os.path.join(FOLDER, "zone_bar.html")
fig.write_html(path)

heights = [int(v) for v in fig.data[0].y]              # 그래프에 들어간 값
print("제목:", fig.layout.title.text)
print("막대:", dict(zip(fig.data[0].x, heights)))
print("합계 확인:", sum(heights) == len(df), sum(heights))
print("저장:", os.path.exists(path))