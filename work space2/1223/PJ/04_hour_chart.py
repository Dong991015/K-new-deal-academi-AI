# 슬라이드 21. 실습 - 시간대별 선그래프 (학생용)
#
# ■ 문제  0건을 빼고 그린 선과 넣고 그린 선을 비교해, 빠진 시간이 그래프를 어떻게 왜곡하는지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - dt.hour, groupby, reindex(fill_value=0)
#   - px.line(markers), update_xaxes, update_yaxes
#   - add_vline, fig.write_html, fig.data
#
# ■ 할 일
#   ① 시간대별 건수를 그대로 쓴 선그래프 만들기
#   ② 0~23시를 모두 채운 선그래프 만들기
#   ③ 두 그래프의 점 개수와 12시 값 비교해 출력
#   ④ ②에 2시간 눈금, 0부터 시작하는 세로축, 가장 많은 시간의 세로선 추가
#   ⑤ hour_line.html로 저장하고 점심시간에 대한 해석을 한 줄로 출력
#
# ■ 출력 예
#   점 개수: 17 / 24
#   12시: [] / [0]
#   가장 많은 시간: 14 시 / 저장: True
#   정리: 채우지 않으면 12시에도 11건쯤 있는 것처럼 보인다.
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

# ① 시간대별 건수를 그대로 쓴 선그래프 만들기
hour = df.groupby(df["시각"].dt.hour).size()  # dt.hour로 시만 꺼내고 groupby로 시간마다 건수를 센다. 기록이 없는 시간은 빠진다
fig1 = px.line(x=hour.index, y=hour.values, markers=True)  # px.line과 markers로 있는 시간만 점과 선으로 이어, 0건 시간이 빠진 그래프를 만든다

# ② 0~23시를 모두 채운 선그래프 만들기
full = hour.reindex(range(24), fill_value=0)  # reindex로 0~23시를 모두 넣고, 빠진 시간은 fill_value=0으로 0건을 채운다
fig2 = px.line(x=full.index, y=full.values, markers=True)  # 채운 24개 시간으로 다시 그려, 0건인 시간도 점에 보이게 한다

# ③ 두 그래프의 점 개수와 12시 값 비교해 출력
print("점 개수:", len(fig1.data[0].x), "/", len(fig2.data[0].x))  # fig.data에서 점의 x 개수를 세어, 빠진 그래프 17개와 채운 그래프 24개를 비교한다
noon1 = [int(y) for x, y in zip(fig1.data[0].x, fig1.data[0].y) if int(x) == 12]  # 첫 그래프에서 12시 점을 찾는다. 12시가 없으면 빈 목록 []이 된다
noon2 = [int(y) for x, y in zip(fig2.data[0].x, fig2.data[0].y) if int(x) == 12]  # 둘째 그래프에서 12시 점을 찾는다. 채워 넣었으면 [0]이 된다
print("12시:", noon1, "/", noon2)  # 12시 값을 나란히 출력해, 채우지 않으면 12시 점이 없다는 것을 확인한다

# ④ ②에 2시간 눈금, 0부터 시작하는 세로축, 가장 많은 시간의 세로선 추가
fig2.update_xaxes(dtick=2)  # update_xaxes의 dtick=2로 가로축 눈금을 2시간마다 찍어, 0~23시를 읽기 쉽게 한다
fig2.update_yaxes(rangemode="tozero")  # update_yaxes의 rangemode="tozero"로 세로축을 0부터 시작해, 건수 높이를 과장하지 않는다
ys = list(fig2.data[0].y)  # fig.data에서 채운 그래프의 건수를 목록으로 꺼내, 가장 큰 값의 위치를 찾게 한다
peak = int(fig2.data[0].x[ys.index(max(ys))])  # 건수가 가장 큰 점의 시를 꺼내, 세로선을 그을 시간을 정한다
fig2.add_vline(x=peak)  # add_vline으로 가장 많은 시간에 세로선을 그어, 피크가 몇 시인지 그래프에서 바로 보이게 한다

# ⑤ hour_line.html로 저장하고 점심시간에 대한 해석을 한 줄로 출력
path = os.path.join(FOLDER, "hour_line.html")  # 저장 폴더와 파일 이름을 이어, hour_line.html의 저장 위치를 만든다
fig2.write_html(path)  # write_html로 0~23시를 채운 그래프를 html 파일로 저장한다
print("가장 많은 시간:", peak, "시 / 저장:", os.path.exists(path))  # 가장 많은 시간과 저장 여부를 출력 예처럼 한 줄로 보여 준다
print("정리: 채우지 않으면 12시에도 11건쯤 있는 것처럼 보인다.")  # 12시가 빠지면 11시 11건과 13시 11건이 바로 이어져, 점심에도 일이 있는 것처럼 보인다는 해석을 적는다

print("==========================================")
# 교수님 정답코드
import pandas as pd

df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])

FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)

hour = df.groupby(df["시각"].dt.hour).size()
raw = pd.DataFrame({"시": hour.index, "건수": hour.values})        # 있는 시간만

full = hour.reindex(range(24), fill_value=0)
table = pd.DataFrame({"시": full.index, "건수": full.values})      # 24시간 모두

fig1 = px.line(raw, x="시", y="건수", markers=True)
fig2 = px.line(table, x="시", y="건수", markers=True, title="이벤트는 14시에 가장 많고 12시에는 없다")

print("점 개수:", len(fig1.data[0].x), "/", len(fig2.data[0].x))
print("12시:", raw.loc[raw["시"] == 12, "건수"].tolist(), "/", table.loc[table["시"] == 12, "건수"].tolist())

peak = int(full.idxmax())                              # 가장 많은 시간
fig2.update_xaxes(dtick=2)                             # 2시간마다 눈금
fig2.update_yaxes(rangemode="tozero")                  # 0부터 시작
fig2.add_vline(x=peak, line_dash="dash", line_color="#F2992E")     # 세로 점선

path = os.path.join(FOLDER, "hour_line.html")
fig2.write_html(path)
print("가장 많은 시간:", peak, "시 / 저장:", os.path.exists(path))
print("정리: 채우지 않으면 12시에도 11건쯤 있는 것처럼 보인다.")
