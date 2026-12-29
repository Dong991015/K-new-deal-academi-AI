import os
# 파일과 폴더 경로를 다루기 위한 표준 라이브러리 os를 불러옵니다.
import pandas as pd
# 표 형태의 데이터(DataFrame)를 만들고 다루기 위해 pandas를 pd라는 별칭으로 불러옵니다.
import plotly.graph_objects as go
# 인터랙티브 표(go.Table) 같은 그래프를 그리기 위해 plotly.graph_objects를 go로 불러옵니다.
from daily_report import add_section
# 같은 폴더의 daily_report.py에서 보고서 절을 추가하는 add_section 함수를 불러옵니다.

# 주어진 데이터
# 아래부터는 실습 문제에서 기본으로 제공하는 데이터 정의 부분입니다.
stages = pd.DataFrame([
# 각 단계의 이름, 담당자, 확인 항목을 담은 표(DataFrame)를 만듭니다.
    {"단계": "카메라 입력", "담당자": "관제 엔지니어", "확인 항목": "야간 조명에서 사람 상자가 나오는가"},
    # 1단계(카메라 입력) 행 데이터입니다.
    {"단계": "감지", "담당자": "관제 엔지니어", "확인 항목": "적재물 뒤 놓친 장면 수"},
    # 2단계(감지) 행 데이터입니다.
    {"단계": "판정", "담당자": "안전관리자", "확인 항목": "지게차 3m·2초 조건이 통로 규칙과 같은가"},
    # 3단계(판정) 행 데이터입니다.
    {"단계": "알림", "담당자": "관제 요원", "확인 항목": "경보 후 10초 안에 경광등이 켜졌나"},
    # 4단계(알림) 행 데이터입니다.
    {"단계": "조치", "담당자": "관리감독자", "확인 항목": "알림이 잘 가는지"},
    # 5단계(조치) 행 데이터입니다.
    {"단계": "보고", "담당자": "안전관리자", "확인 항목": "주간 경보 건수·조치 완료 비율"},
    # 6단계(보고) 행 데이터입니다.
])
# stages DataFrame 생성을 마칩니다.
roles = pd.DataFrame([["카메라 입력", "○", "●", "-", "-"], ["감지", "-", "●", "○", "-"],
# 단계별 역할 기호(●: 주관, ○: 참여, -: 무관)를 담은 역할표를 만듭니다.
                      ["판정", "●", "○", "-", "○"], ["알림", "○", "○", "●", "○"],
                      # 판정·알림 단계의 역할 기호 행들입니다.
                      ["조치", "○", "-", "●", "○"], ["보고", "●", "○", "-", "○"]],
                      # 조치·보고 단계의 역할 기호 행들입니다.
                     columns=["단계", "안전관리자", "관제 엔지니어", "관제 요원", "관리감독자"])
                     # 역할표의 열(column) 이름을 지정합니다.
FOLDER = os.path.join("safety_note", "day21")
# 결과 파일들을 저장할 폴더 경로("safety_note/day21")를 운영체제에 맞게 만듭니다.

os.makedirs(FOLDER, exist_ok=True)
# 저장 폴더가 없으면 새로 만들고, 이미 있으면 오류 없이 넘어갑니다.

role_cols = [c for c in roles.columns if c != "단계"]
# 역할표에서 "단계"를 제외한 담당자 역할 열 이름 목록을 만듭니다.

lead_count_issues = []
# 검사 1(단계별 주관 ●가 1명인지)에서 문제가 나온 단계 이름을 담을 리스트입니다.
owner_match_issues = []
# 검사 2(단계표 담당자와 역할표 주관이 일치하는지)에서 문제가 나온 단계 이름을 담을 리스트입니다.
clarity_issues = []
# 검사 3(확인 항목이 비었거나 "잘"이 들어갔는지)에서 문제가 나온 단계 이름을 담을 리스트입니다.

for i in range(len(stages)):
# 단계 수만큼 반복하면서 각 단계의 정합성을 검사합니다.
    stage_name = stages.loc[i, "단계"]
    # i번째 행의 단계 이름을 가져옵니다.
    owner = stages.loc[i, "담당자"]
    # i번째 행에 적힌 담당자 이름을 가져옵니다.
    check_item = str(stages.loc[i, "확인 항목"] or "").strip()
    # i번째 행의 확인 항목을 문자열로 바꾸고 앞뒤 공백을 제거합니다.

    role_row = roles[roles["단계"] == stage_name].iloc[0]
    # 역할표에서 현재 단계 이름과 일치하는 행 한 줄을 꺼냅니다.
    leads = [col for col in role_cols if role_row[col] == "●"]
    # 해당 단계에서 주관("●")으로 표시된 역할들을 모두 찾습니다.

    if len(leads) != 1:
    # 주관이 정확히 1명이 아니면 검사 1 문제로 기록합니다.
        lead_count_issues.append(stage_name)
        # 문제가 있는 단계 이름을 lead_count_issues에 추가합니다.

    if owner not in role_cols or role_row.get(owner) != "●":
    # 단계표의 담당자가 역할표에서 주관("●")이 아니면 검사 2 문제로 기록합니다.
        owner_match_issues.append(stage_name)
        # 문제가 있는 단계 이름을 owner_match_issues에 추가합니다.

    if (check_item == "") or ("잘" in check_item):
    # 확인 항목이 비어 있거나 모호한 표현인 "잘"이 포함되면 검사 3 문제로 기록합니다.
        clarity_issues.append(stage_name)
        # 문제가 있는 단계 이름을 clarity_issues에 추가합니다.

if not lead_count_issues:
# 검사 1에 문제가 없으면 통과 메시지를 출력합니다.
    print("주관 1명: 통과")
    # 검사 1 통과 결과를 화면에 출력합니다.
else:
# 검사 1에 문제가 있으면 문제 단계 목록을 출력합니다.
    print(f"주관 1명: 확인 필요 {lead_count_issues}")
    # 검사 1에서 걸린 단계들을 출력합니다.

if not owner_match_issues:
# 검사 2에 문제가 없으면 통과 메시지를 출력합니다.
    print("담당자 = 주관: 통과")
    # 검사 2 통과 결과를 화면에 출력합니다.
else:
# 검사 2에 문제가 있으면 문제 단계 목록을 출력합니다.
    print(f"담당자 = 주관: 확인 필요 {owner_match_issues}")
    # 검사 2에서 걸린 단계들을 출력합니다.

if not clarity_issues:
# 검사 3에 문제가 없으면 통과 메시지를 출력합니다.
    print("확인 항목 구체적: 통과")
    # 검사 3 통과 결과를 화면에 출력합니다.
else:
# 검사 3에 문제가 있으면 문제 단계 목록을 출력합니다.
    print(f"확인 항목 구체적: 확인 필요 {clarity_issues}")
    # 검사 3에서 걸린 단계들을 출력합니다.

stages.to_csv(os.path.join(FOLDER, "stages.csv"), index=False, encoding="utf-8-sig")
# 단계표를 safety_note/day21/stages.csv 파일로 저장합니다(엑셀 한글 깨짐 방지용 utf-8-sig).
roles.to_csv(os.path.join(FOLDER, "roles.csv"), index=False, encoding="utf-8-sig")
# 역할표를 safety_note/day21/roles.csv 파일로 저장합니다.
print("저장: stages.csv, roles.csv")
# CSV 저장이 끝났음을 화면에 알립니다.

issues_summary = []
# 관리자 보고에 넣을 (문제 유형, 단계명) 쌍을 모을 리스트입니다.
for s in lead_count_issues:
# 검사 1 문제 단계들을 요약 리스트에 담습니다.
    issues_summary.append(("주관 1명", s))
    # ("주관 1명", 단계명) 형태로 추가합니다.
for s in owner_match_issues:
# 검사 2 문제 단계들을 요약 리스트에 담습니다.
    issues_summary.append(("담당자 = 주관", s))
    # ("담당자 = 주관", 단계명) 형태로 추가합니다.
for s in clarity_issues:
# 검사 3 문제 단계들을 요약 리스트에 담습니다.
    issues_summary.append(("확인 항목 구체적", s))
    # ("확인 항목 구체적", 단계명) 형태로 추가합니다.

problem_stages = set(lead_count_issues + owner_match_issues + clarity_issues)
# 중복을 없앤 문제 단계 집합을 만듭니다.
print("[관리자 보고]")
# 관리자 보고 섹션 제목을 출력합니다.
print(f"  {len(stages)}개 단계 중 {len(problem_stages)}개 단계에서 문제가 나왔다: {issues_summary}")
# 전체 단계 수, 문제 단계 수, 세부 문제 목록을 첫째 줄로 출력합니다.
print("  조치 단계는 담당자를 관리감독자로 확정하고, 확인 항목을 '조치 완료까지 걸린 시간'처럼 셀 수 있게 고친다.")
# 관리자 보고 둘째 줄(개선 권고 사항)을 출력합니다.

merged = pd.merge(stages, roles, on="단계", how="left")
# 단계표와 역할표를 "단계" 기준으로 합쳐서 한 개의 표로 만듭니다.

row_colors = []
# 각 행의 배경색을 저장할 리스트입니다.
for stage_name in merged["단계"]:
# 합쳐진 표의 행을 하나씩 확인합니다.
    if stage_name in problem_stages:
    # 문제가 있는 단계면 연한 빨간색으로 강조합니다.
        row_colors.append("#FAD4D4")
        # 문제 행 강조 색상 코드를 추가합니다.
    else:
    # 문제가 없는 단계는 흰색 배경을 사용합니다.
        row_colors.append("#FFFFFF")
        # 일반 행 배경 색상 코드를 추가합니다.

cell_fill_colors = [row_colors for _ in merged.columns]
# 모든 열에 각 행의 배경색 리스트가 적용되도록 2차원 형태로 맞춥니다.

fig = go.Figure(
# Plotly 표(Table) 객체를 생성합니다.
    data=[
    # 표에 들어갈 데이터를 리스트로 전달합니다.
        go.Table(
        # HTML/인터랙티브 표를 그리는 go.Table을 설정합니다.
            header=dict(
            # 표 머리글(열 제목) 스타일을 지정합니다.
                values=list(merged.columns),
                # 머리글 텍스트로 합쳐진 표의 열 이름들을 넣습니다.
                fill_color="#33395C",
                # 머리글 배경색을 어두운 남색으로 지정합니다.
                font=dict(color="white", size=13),
                # 머리글 글자색을 흰색, 크기를 13으로 설정합니다.
                align="center",
                # 머리글 텍스트를 가운데 정렬합니다.
                height=36,
                # 머리글 높이를 36px로 지정합니다.
            ),
            cells=dict(
            # 표 본문 셀 스타일과 값을 지정합니다.
                values=[merged[col].tolist() for col in merged.columns],
                # 각 열의 데이터를 리스트로 변환해 셀 값으로 넣습니다.
                fill_color=cell_fill_colors,
                # 문제 행이 빨간색으로 칠해지도록 셀 배경색을 지정합니다.
                font=dict(color="#222222", size=12),
                # 셀 글자색과 크기를 설정합니다.
                align="center",
                # 셀 텍스트를 가운데 정렬합니다.
                height=34,
                # 셀 높이를 34px로 지정합니다.
            ),
        )
    ]
)
# go.Figure 생성을 마칩니다.

fig.update_layout(
# 표의 전체 제목과 여백, 크기를 설정합니다.
    title="관제 노트 - 단계표와 역할표 (빨간 행은 확인 필요)",
    # 그림 상단 제목을 지정합니다.
    width=920,
    # 그림 가로 너비를 920px로 맞춥니다.
    margin=dict(l=10, r=10, t=50, b=10),
    # 그림 바깥 여백을 설정합니다.
)
# 레이아웃 설정을 마칩니다.

html_path = os.path.join(FOLDER, "c5_control_note.html")
# 저장할 HTML 파일 경로(safety_note/day21/c5_control_note.html)를 만듭니다.
fig.write_html(html_path, include_plotlyjs="cdn")
# 완성된 표를 단독 HTML 파일로 저장합니다.

opinion = "조치 단계는 담당자를 관리감독자로 확정하고, 확인 항목을 '조치 완료까지 걸린 시간'처럼 셀 수 있게 고친다."
# 보고서 6절에 들어갈 한 문장 판단 내용을 변수에 담습니다.
add_section(6, "확정", table=merged, fig=fig, opinion=opinion)
# daily_report.py의 6절("운영 전에 고칠 것")을 확정 상태로 채우고 report.html을 갱신합니다.