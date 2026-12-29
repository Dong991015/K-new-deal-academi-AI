import os
# 운영체제 경로를 다루기 위한 모듈을 불러옵니다.
import pandas as pd
# 표(DataFrame) 데이터를 읽고 다루기 위한 pandas를 불러옵니다.
import plotly.express as px
# 막대그래프 등 인터랙티브 차트를 쉽게 그리기 위한 plotly.express를 불러옵니다.
from daily_report import add_section
# 실습 보고서 HTML에 절(섹션)을 추가하는 함수를 불러옵니다.

# 주어진 데이터
df = pd.read_csv("data/role_table.csv", encoding="utf-8-sig")
# 한글 깨짐을 막기 위해 utf-8-sig 인코딩으로 역할표 CSV 파일을 읽어옵니다.
roles = list(df.columns[1:])
# 첫 번째 열('단계')을 제외한 나머지 열 이름들을 역할 목록으로 만듭니다.
FOLDER = os.path.join("safety_note", "day21")
# 결과 파일들을 저장할 폴더 경로('safety_note/day21')를 만듭니다.


def check(df):
    # 각 단계별로 주관('●') 개수가 1개가 아닌 단계를 찾아 돌려주는 함수를 정의합니다.
    issues = []
    # 문제가 있는 단계 이름을 담을 빈 리스트를 만듭니다.
    for _, row in df.iterrows():
        # 역할표의 각 행(단계)을 순서대로 꺼내 반복합니다.
        lead_count = sum(row[r] == "●" for r in roles)
        # 해당 단계에서 주관('●')을 맡은 역할이 몇 개인지 셉니다.
        if lead_count != 1:
            # 주관이 정확히 1명이 아니면(0명이거나 2명 이상이면) 규칙 위반으로 봅니다.
            issues.append(row["단계"])
            # 문제가 발생한 단계 이름을 리스트에 추가합니다.
    return issues
    # 문제가 있는 단계 목록을 반환합니다.


before = check(df)
# 고치기 전 역할표에 어떤 단계가 잘못되었는지 검사합니다.
print("고치기 전:", before if before else "문제 없음")
# 고치기 전 검사 결과를 화면에 출력합니다.

fixed_df = df.copy()
# 원본 데이터를 실수로 망가뜨리지 않도록 복사본을 만듭니다.

alert_idx = fixed_df[fixed_df["단계"] == "알림"].index[0]
# '알림' 단계가 위치한 행 번호(인덱스)를 찾습니다.
for r in roles:
    # 모든 역할을 순회하며 '알림' 단계의 주관을 정리합니다.
    if r == "관제 요원":
        # 알림 주관은 관제 요원만 해야 하므로
        fixed_df.loc[alert_idx, r] = "●"
        # 관제 요원 칸을 주관('●')으로 설정합니다.
    elif fixed_df.loc[alert_idx, r] == "●":
        # 다른 역할이 원래 주관('●')이었다면
        fixed_df.loc[alert_idx, r] = "○"
        # 협조('○')로 내려서 중복 주관을 없앱니다.

report_idx = fixed_df[fixed_df["단계"] == "보고"].index[0]
# '보고' 단계가 위치한 행 번호(인덱스)를 찾습니다.
for r in roles:
    # 모든 역할을 순회하며 '보고' 단계의 주관을 정리합니다.
    if r == "안전관리자":
        # 보고 주관은 안전관리자가 맡아야 하므로
        fixed_df.loc[report_idx, r] = "●"
        # 안전관리자 칸을 주관('●')으로 설정합니다.
    elif fixed_df.loc[report_idx, r] == "●":
        # 다른 역할이 원래 주관('●')이었다면
        fixed_df.loc[report_idx, r] = "○"
        # 협조('○')로 내려서 주관이 한 명이 되게 맞춥니다.

after = check(fixed_df)
# 고친 뒤 역할표에 문제가 남아 있는지 다시 검사합니다.
print("고친 뒤:", after if after else "문제 없음")
# 고친 뒤 검사 결과를 출력합니다(문제가 없으면 '문제 없음').

summary_rows = []
# 역할별 주관·협조 개수를 모을 리스트를 만듭니다.
for r in roles:
    # 역할마다 주관('●')과 협조('○') 횟수를 집계합니다.
    lead_cnt = int((fixed_df[r] == "●").sum())
    # 해당 역할이 주관('●')인 단계 수를 정수로 계산합니다.
    support_cnt = int((fixed_df[r] == "○").sum())
    # 해당 역할이 협조('○')인 단계 수를 정수로 계산합니다.
    print(f"{r}: 주관 {lead_cnt} 협조 {support_cnt}")
    # 출력 예시 형식에 맞춰 역할별 업무량을 출력합니다.
    summary_rows.append({"역할": r, "구분": "주관 ●", "개수": lead_cnt})
    # 그래프용 데이터에 주관 행을 추가합니다.
    summary_rows.append({"역할": r, "구분": "협조 ○", "개수": support_cnt})
    # 그래프용 데이터에 협조 행을 추가합니다.

summary_df = pd.DataFrame(summary_rows)
# 집계한 리스트를 Plotly에 넣기 좋은 DataFrame 형태로 변환합니다.

max_support = summary_df[summary_df["구분"] == "협조 ○"]["개수"].max()
# 협조 횟수 중 가장 큰 값을 구합니다.
top_support_roles = summary_df[
    (summary_df["구분"] == "협조 ○") & (summary_df["개수"] == max_support)
]["역할"].tolist()
# 협조 횟수가 최댓값과 같은 역할들을(동점이면 모두) 리스트로 추출합니다.
print(
    f"[관리자 보고] 협조가 가장 많은 역할은 {top_support_roles}"
    f"({max_support}개 단계)라 주간 관제 회의에 항상 참석한다."
)
# 관리자 보고 문구를 출력합니다.

os.makedirs(FOLDER, exist_ok=True)
# 저장 폴더가 아직 없어도 오류가 나지 않도록 생성합니다.
fixed_csv_path = os.path.join(FOLDER, "role_table_fixed.csv")
# 수정된 역할표를 저장할 CSV 파일 경로를 만듭니다.
fixed_df.to_csv(fixed_csv_path, index=False, encoding="utf-8-sig")
# 행 번호(index)는 빼고 한글이 깨지지 않게 CSV로 저장합니다.

fig = px.bar(
    summary_df,
    x="역할",
    y="개수",
    color="구분",
    barmode="group",
    text="개수",
    title="고친 역할표의 역할별 업무량",
    labels={"구분": "표시"},
    color_discrete_map={"주관 ●": "#5D77FB", "협조 ○": "#B9C5FF"},
)
# 역할별 주관·협조 개수를 나란한 막대그래프(group)로 생성합니다.
fig.update_traces(textposition="inside")
# 각 막대 안쪽에 숫자가 표시되도록 설정합니다.

chart_path = os.path.join(FOLDER, "c2_role_fix.html")
# 그래프를 저장할 HTML 파일 경로를 만듭니다.
fig.write_html(chart_path)
# 완성된 인터랙티브 그래프를 HTML 파일로 저장합니다.

add_section(
    3,
    "확정",
    table=fixed_df,
    fig=fig,
    opinion="알림·보고 주관을 정리해 모든 단계의 책임자를 1명으로 맞췄고, 협조가 가장 많은 역할은 주간 관제 회의에 함께 참석해야 한다.",
)
# 보고서 3절('단계별 역할 분담')에 수정된 표, 그래프, 한 문장 판단을 '확정' 상태로 반영합니다.