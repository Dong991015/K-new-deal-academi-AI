# 종합 실습 ②. 근무조별 유형 비교 그래프  # 이번 실습 제목을 적어, 근무조와 유형으로 묶은 그래프를 그리는 파일임을 표시한다
# 목표: 근무조와 유형으로 묶은 막대그래프를 그리고, 근무조마다 가장 많은 유형과 그 비율을 찾는다  # 문제의 목표를 적어, 그래프 저장과 1위 유형 출력을 모두 해야 함을 기억한다

import os  # 폴더를 만들고 저장 경로를 이으려고 os를 불러온다
import pandas as pd  # 표를 읽고 근무조·유형별로 묶으려고 pandas를 pd라는 짧은 이름으로 불러온다
import plotly.express as px  # 근무조별 묶음 막대그래프를 그리려고 plotly.express를 px라는 짧은 이름으로 불러온다

df = pd.read_csv("data/events.csv", encoding="utf-8-sig",  # 주어진 이벤트 표를 읽고, 한글이 깨지지 않게 한다
                 dtype={"작업자번호": str}, parse_dates=["시각"])  # 작업자번호 앞의 0이 사라지지 않게 글자로 읽고, 시각을 날짜·시간으로 읽는다
FOLDER = os.path.join("safety_note", "day17")  # 그래프를 저장할 폴더 위치를 만든다
os.makedirs(FOLDER, exist_ok=True)  # 폴더가 없으면 만들고, 이미 있으면 그대로 둔다
ORDER = ["오전조", "오후조", "야간조"]  # 그래프와 출력에서 근무조 순서를 오전·오후·야간으로 고정한다
COLORS = {"안전모 미착용": "#5B75F5", "위험구역 침범": "#F2992E", "출입 미승인": "#2E9E7A", "유형 미상": "#B8BDC9"}  # 유형마다 막대 색을 고정한다

df["근무조"] = "야간조"  # 근무조 기본값을 야간조로 두어, 오전·오후가 아닌 나머지 시간이 자동으로 야간조가 되게 한다
hour = df["시각"].dt.hour  # dt.hour로 시각에서 시(0~23)만 꺼내, 몇 시인지 숫자로 비교할 수 있게 한다
df.loc[(hour >= 6) & (hour <= 13), "근무조"] = "오전조"  # loc[조건, 열]로 6시부터 13시까지인 행만 오전조로 바꾼다
df.loc[(hour >= 14) & (hour <= 21), "근무조"] = "오후조"  # loc[조건, 열]로 14시부터 21시까지인 행만 오후조로 바꾼다

table = df.groupby(["근무조", "유형"]).size().reset_index(name="건수")  # 근무조와 유형 두 기준으로 묶어 건수를 세고, 그래프에 쓸 표로 만든다
table["비율"] = table["건수"] / table.groupby("근무조")["건수"].transform("sum") * 100  # transform('sum')으로 같은 근무조 합계를 행마다 붙인 뒤, 그 근무조 안에서 차지하는 비율(%)을 만든다

fig = px.bar(table, x="근무조", y="건수", color="유형", barmode="group",  # color로 유형별 색을 나누고, barmode='group'으로 막대를 나란히 놓는다
             color_discrete_map=COLORS, category_orders={"근무조": ORDER})  # COLORS로 유형 색을 고정하고, category_orders로 근무조 순서를 오전·오후·야간으로 고정한다
path = os.path.join(FOLDER, "shift_type.html")  # 저장 폴더와 파일 이름을 이어, shift_type.html의 저장 위치를 만든다
fig.write_html(path)  # write_html로 묶음 막대그래프를 html 파일로 저장한다

for shift in ORDER:  # ORDER 순서대로 근무조를 하나씩 꺼내, 오전·오후·야간 순으로 1위 유형을 출력한다
    part = table.loc[table["근무조"] == shift]  # loc[조건, 열]처럼 이번 근무조 행만 골라, 그 근무조 안의 유형만 비교한다
    total = int(part["건수"].sum())  # 이번 근무조의 전체 건수를 더해, '57건'처럼 출력에 쓴다
    top = part.loc[part["건수"] == part["건수"].max()]  # idxmax는 동점이어도 하나만 알려 주므로, 건수 == 최대값인 유형을 모두 고른다
    names = " · ".join(top["유형"])  # 1위 유형 이름을 가운뎃점으로 이어, 동점이면 '안전모 미착용 · 위험구역 침범'처럼 모두 보여 준다
    count = int(top["건수"].iloc[0])  # 1위 유형의 건수를 꺼내, 동점이면 같은 건수를 한 번만 보여 준다
    pct = round(count / total * 100, 1)  # 1위 건수를 근무조 합계로 나누고 100을 곱한 뒤 소수 첫째 자리까지 반올림한다
    tie = " 동점" if len(top) > 1 else ""  # 1위 유형이 둘 이상이면 ' 동점'을 붙이고, 하나면 빈 글자로 둔다
    print(f"{shift} {total}건: {names} {count}건{tie} ({pct}%)")  # 근무조, 전체 건수, 1위 유형, 건수, 동점 여부, 비율을 출력 예와 같은 한 줄로 보여 준다

graph_n = int(sum(sum(bar.y) for bar in fig.data))  # fig.data에서 유형별 막대 높이를 모두 더해, 그래프에 들어간 건수 합계를 구한다
print("그래프 합계:", graph_n, "/ 전체:", len(df), "/ 저장:", os.path.exists(path))  # 그래프 합계와 전체 건수가 같은지, 파일이 저장됐는지 출력 예처럼 한 줄로 보여 준다
print("정리: 야간조는 13건뿐이라 한두 건만 달라져도 비율이 크게 바뀐다.")  # 건수가 적은 근무조는 한두 건 차이로 비율이 크게 바뀌므로, 비율을 조심해서 읽어야 하는 이유를 적는다
