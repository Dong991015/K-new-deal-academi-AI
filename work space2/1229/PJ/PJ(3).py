import os
# 운영체제 경로 생성(makedirs, join) 같은 파일/폴더 관리 기능을 쓰기 위해 불러온다.
import pandas as pd
# 표(DataFrame) 형태로 CSV 데이터를 읽고 다루기 위해 pandas를 불러온다.
import plotly.graph_objects as go
# 표 모양의 인터랙티브 그래프(go.Table)를 그리기 위해 plotly.graph_objects를 불러온다.
from daily_report import add_section
# 수업에서 제공하는 보고서 저장 함수 add_section을 불러온다.

# 주어진 데이터
df = pd.read_csv("data/role_table.csv", encoding="utf-8-sig")              # ● 주관  ○ 협조  - 관여 안 함
# 한글이 깨지지 않도록 utf-8-sig 인코딩으로 역할표 CSV 파일을 읽어 DataFrame(df)에 저장한다.

# 여기에 코드를 작성하세요
roles = df.columns[1:]
# 첫 번째 열('단계')을 제외한 나머지 열 이름들을 역할 목록으로 가져온다.

lead_counts = []
# 각 단계별 주관(●) 개수를 순서대로 담을 빈 리스트를 만든다.

for i in range(len(df)):
# 역할표의 모든 행(단계)을 0번부터 마지막 행까지 하나씩 순회한다.
    count = 0
    # 현재 단계에서 주관(●)을 맡은 사람의 수를 세기 위해 0으로 초기화한다.
    for role in roles:
    # 현재 단계의 모든 역할 열을 하나씩 확인한다.
        if df.loc[i, role] == "●":
        # i번째 행, role 열의 값이 '●'(주관)인지 검사한다.
            count += 1
            # 주관이 맞으면 카운트를 1 증가시킨다.
    lead_counts.append(count)
    # 해당 단계에서 센 주관 수 를 리스트에 추가한다.

df["주관 수"] = lead_counts
# 계산한 주관 수 리스트를 DataFrame의 새 열 '주관 수'로 추가한다.

print(df[["단계", "주관 수"]])
# 출력 예와 같이 '단계'와 '주관 수' 열만 골라 화면에 출력한다.

problem_stages = df.loc[df["주관 수"] != 1, "단계"].tolist()
# 주관 수가 1이 아닌(0명이거나 2명 이상인) 문제 행만 골라 '단계' 이름을 파이썬 리스트로 만든다.

print(f"확인 필요: {problem_stages}")
# 확인이 필요한 단계 목록을 지정된 형식대로 출력한다.

for stage in problem_stages:
# 문제가 있는 단계 이름을 하나씩 꺼내 반복한다.
    print(f"[관리자 보고] '{stage}' 단계는 주관자가 1명이 아니므로 책임자를 다시 정해야 한다.")
    # 각 문제 단계마다 관리자에게 알리는 보고 문구를 한 줄씩 출력한다.

os.makedirs("out", exist_ok=True)
# 결과 HTML 파일을 저장할 out 폴더가 없으면 만들고, 이미 있으면 넘어간다.

row_colors = ["#FFD6D6" if count != 1 else "#FFFFFF" for count in df["주관 수"]]
# 주관 수가 1이 아닌 행은 연한 빨간색(#FFD6D6), 정상 행은 흰색(#FFFFFF)으로 행 배경색을 정한다.

cell_fill_colors = [row_colors for _ in df.columns]
# Plotly의 go.Table은 열 단위로 색상을 받으므로, 모든 열에 같은 행 색상 목록을 적용한다.

fig = go.Figure(
# 시각화할 Plotly Figure 객체를 생성한다.
    data=[
        go.Table(
        # 표 형태로 결과를 보여주기 위해 go.Table을 사용한다.
            header=dict(
            # 표의 머리글(열 제목) 스타일을 설정한다.
                values=list(df.columns),
                # DataFrame의 모든 열 이름을 표 헤더로 사용한다.
                fill_color="#33395C",
                # 헤더 배경색을 어두운 남색으로 지정한다.
                font=dict(color="white", size=13),
                # 헤더 글자색을 흰색, 크기를 13으로 지정한다.
                align="left",
                # 헤더 텍스트를 왼쪽 정렬한다.
            ),
            cells=dict(
            # 표의 본문 셀 값과 스타일을 설정한다.
                values=[df[col] for col in df.columns],
                # 각 열의 데이터를 리스트로 묶어 표 셀에 넣는다.
                fill_color=cell_fill_colors,
                # 문제 있는 행이 빨갛게 표시되도록 계산한 셀 배경색을 적용한다.
                font=dict(color="#222222", size=12),
                # 셀 글자색과 크기를 지정한다.
                align="left",
                # 셀 텍스트를 왼쪽 정렬한다.
            ),
        )
    ]
)
# go.Figure 생성을 마무리한다.

fig.update_layout(title="단계별 역할표 검사 결과 (주관 수 != 1 강조)", width=900, height=360)
# 표의 제목과 가로·세로 크기를 설정한다.

fig.write_html("out/p3_role_check.html")
# 완성된 표 시각화를 out/p3_role_check.html 파일로 저장한다.

opinion = "알림 단계는 주관자가 2명이고 보고 단계는 주관자가 0명이므로 책임자를 다시 정해야 한다."
# 문서 3절 '내 판단' 칸에 들어갈 한 문장 요약을 만든다.

add_section(3, "초안", table=df[["단계", "주관 수"]], fig=fig, opinion=opinion)
# 보고서 3절('단계별 역할 분담')에 요약 표, 강조된 표 그래프, 내 판단을 초안 상태로 추가한다.