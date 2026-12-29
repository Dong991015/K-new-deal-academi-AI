import os
# 폴더 생성이나 경로 결합 같은 운영체제 기능을 쓰기 위해 불러옵니다.

import pandas as pd
# CSV 파일을 읽고 표(DataFrame) 형태로 다루기 위해 불러옵니다.

import plotly.graph_objects as go
# 표 모양의 시각화 그래프(go.Table)를 그리기 위해 불러옵니다.

from daily_report import add_section
# 완성한 표와 판단을 리포트 문서의 특정 절에 저장하는 함수를 불러옵니다.

# 주어진 데이터
df = pd.read_csv("data/cases.csv", encoding="utf-8-sig")
# 한글이 깨지지 않게 UTF-8(BOM 포함) 인코딩으로 사례 CSV 파일을 읽어옵니다.

my_case = ["공공 지하철역 안전 관제", "공공", "쓰러짐·배회", "역무실 관제 요원",
           "쓰러짐 알림을 10초 안에 받음", "사람이 많은 시간에 가림", "조사 기사 이름과 날짜"]
# 표의 7개 열 순서에 맞춰 추가할 새 조사 사례 한 건을 리스트로 만듭니다.

print(f"처음 사례 수: {len(df)}")
# 새 사례를 넣기 전 기존 사례가 몇 건인지 출력합니다.

df.loc[len(df)] = my_case
# 현재 행 개수(len(df))를 인덱스로 지정해 새 사례를 표의 맨 아래에 추가합니다.

print(f"추가 후 사례 수: {len(df)}")
# 사례 추가 후 전체 사례 수가 몇 건이 되었는지 출력합니다.

num_df = df[df["효과"].astype(str).str.contains(r"\d", regex=True)]
# '효과' 열을 문자열로 바꾼 뒤 숫자(\d)가 하나라도 포함된 행만 골라냅니다.

print(f"숫자로 효과를 말한 사례 {len(num_df)} 건")
# 숫자가 포함된 효과 사례가 총 몇 건인지 출력합니다.

print(num_df[["사례", "효과"]])
# 숫자로 효과를 표현한 사례들의 '사례'와 '효과' 열만 골라 표 형태로 출력합니다.

industry_counts = df.groupby("업종").size()
# '업종'별로 묶어서 각 업종에 속한 사례 개수를 계산합니다.

industry_counts.name = "count"
# 출력 예의 마지막 줄처럼 시리즈의 이름을 'count'로 지정합니다.

print("업종")
# 업종별 집계 결과임을 알리는 제목을 출력합니다.

print(industry_counts)
# 업종별 사례 수 집계 결과를 출력합니다.

os.makedirs("out", exist_ok=True)
# 결과 파일을 저장할 'out' 폴더가 없으면 만들고, 이미 있으면 넘어갑니다.

df.to_csv("out/my_cases.csv", encoding="utf-8-sig", index=False)
# 추가된 전체 사례 표를 행 번호(index) 없이 CSV 파일로 저장합니다.

print(f"저장: {len(df)} 건")
# 저장을 마친 사례가 총 몇 건인지 출력합니다.

fig = go.Figure(
    data=[
        go.Table(
            header=dict(
                values=list(df.columns),
                fill_color="#33395C",
                font=dict(color="white", size=12),
                align="left",
            ),
            cells=dict(
                values=[df[col] for col in df.columns],
                fill_color="#F8F9FA",
                align="left",
            ),
        )
    ]
)
# 전체 사례 표를 Plotly의 Table 시각화로 구성합니다.

fig.update_layout(width=900, height=360, margin=dict(l=10, r=10, t=10, b=10))
# 리포트 폭에 맞게 표의 가로·세로 크기와 여백을 설정합니다.

fig.write_html("out/p2_case_table.html")
# 만든 표 시각화를 단독 HTML 파일로 저장합니다.

opinion = "정량적 효과가 확인된 사례가 3건이므로, 우리 현장도 도입 전후 감지 시간과 오경보율을 숫자로 기록해야 예산 설득력이 높아진다."
# 문서 1절에 함께 남길 '내 판단' 한 문장을 작성합니다.

add_section(1, "확정", table=num_df[["사례", "효과"]], fig=fig, opinion=opinion)
# 문서 1절을 '확정' 상태로 갱신하며 정량 효과 표, 시각화, 판단 문장을 반영합니다.