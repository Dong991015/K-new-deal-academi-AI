# import os
# import pandas as pd
# import plotly.express as px

# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# hour = df.groupby(df["시각"].dt.hour).size()
# full = hour.reindex(range(24), fill_value=0)               # 0건인 시간도 넣기
# table = pd.DataFrame({"시": full.index, "건수": full.values})
# fig = px.line(table, x="시", y="건수", markers=True,       # markers : 점도 함께
#                title="시간대별 이벤트 건수")

# fig.update_xaxes(dtick=2)                                  # 눈금을 2시간마다
# fig.update_yaxes(rangemode="tozero")                       # 세로축은 0부터
# os.makedirs("out", exist_ok=True)                          # 폴더 생성
# fig.write_html("out/hour_line.html")                       # 파일 생성
# print("점 개수:", len(fig.data[0].x), "/ 합계:", int(sum(fig.data[0].y))) # 점 개수와 합계 출력
# fig.show()                                                 # 그래프 보여주기

# print("==========================================")

# import os
# import pandas as pd
# import plotly.express as px
 
# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# table = df.groupby(["구역", "유형"]).size().reset_index(name="건수")
# colors = {"안전모 미착용": "#5B75F5", "위험구역 침범": "#F2992E",
#           "출입 미승인": "#2E9E7A", "유형 미상": "#B8BDC9"}  # 유형마다 색 고정
 
# fig = px.bar(table, x="구역", y="건수", color="유형", color_discrete_map=colors,
#              category_orders={"구역": ["A구역", "B구역", "C구역", "출입구", "구역 미상"]},
#              title="A구역은 위험구역 침범이 가장 많다")    # 제목에 결론을 쓴다

# fig.update_layout(yaxis_title="건수 (건)", xaxis_title="", font_size=16)
# os.makedirs("out", exist_ok=True)
# fig.write_html("out/zone_type.html")
 
# for part in fig.data:                                      # 색마다 한 묶음
#     print(part.name, int(sum(part.y)), "건")

# fig.show()

print("==========================================")

import csv

# with open('data/events.csv', encoding='utf-8-sig') as fr:
#     for line in fr.readlines():
#         print(line)

with open('data/events.csv', encoding='utf-8-sig') as fr:
    for row in csv.DictReader(fr):
        print(row['구역'])