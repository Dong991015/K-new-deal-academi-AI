import os
# 폴더를 만들고 파일 경로를 이어 붙이기 위해 os 모듈을 불러옵니다.
import pandas as pd
# 조항표와 기능표를 읽고, 붙이고, 빈 칸을 찾기 위해 pandas를 불러옵니다.
import plotly.graph_objects as go
# 대응표를 HTML 표 그림으로 그리기 위해 plotly를 불러옵니다.
from daily_report import add_section
# 오늘 문서 2절에 확정 결과를 넣기 위해 add_section 함수를 불러옵니다.

# 주어진 데이터
# 아래는 조항표 파일 경로, 관제 기능표, 결과 저장 폴더입니다.
articles = pd.read_csv("data/law_articles.csv", encoding="utf-8-sig")
# 조항표를 읽습니다. utf-8-sig는 한글이 깨지지 않게 하는 인코딩입니다.
funcs = pd.DataFrame([
# 관제 기능마다 조항, 관제가 돕는 것, 사람이 할 일을 행으로 넣어 기능표를 만듭니다.
    ["위험구역 침범 경보", "안전보건규칙 제20조", "출입 금지 구역 진입을 알린다", "출입 통제·조치"],
    # 위험구역 침범 경보의 근거 조항과 사람이 할 일을 한 행으로 넣습니다.
    ["보호구 미착용 경보", "안전보건규칙 제32조", "미착용 장면과 시각을 남긴다", "보호구 지급·착용 지도"],
    # 보호구 미착용 경보의 근거 조항과 사람이 할 일을 한 행으로 넣습니다.
    ["난간 밖 신체 감지", "안전보건규칙 제42조", "난간 너머로 나간 순간을 알린다", "난간 보수·작업 중지"],
    # 난간 밖 신체 감지는 조항표에 없는 제42조를 근거로 쓰고 있습니다.
    ["급박한 위험 연락", "산안법 제51조", "관리감독자에게 바로 연락한다", "작업중지·대피 결정"],
    # 급박한 위험 연락의 근거 조항과 사람이 할 일을 한 행으로 넣습니다.
    ["경보 다발 구역 통계", "산안법 제36조", "위험성평가 근거를 만든다", "평가·감소 대책 수립"],
    # 경보 다발 구역 통계의 근거 조항과 사람이 할 일을 한 행으로 넣습니다.
    ["반기 경보·조치 보고", "중처법 시행령 제4조", "반기 현황을 정리한다", "점검·개선 지시"],
    # 반기 경보·조치 보고의 근거 조항과 사람이 할 일을 한 행으로 넣습니다.
    ["재해 영상 보존", "산안법 제57조", "사고 전후 영상을 보존 표시한다", ""],
    # 재해 영상 보존은 근거는 있으나 사람이 할 일이 빈 칸입니다.
    ["영상 열람 요청 처리", "개인정보보호법 제35조", "요청과 처리일을 기록한다", "10일 안에 열람·가림 처리"],
    # 영상 열람 요청 처리의 근거 조항과 사람이 할 일을 한 행으로 넣습니다.
], columns=["관제 기능", "조항", "관제가 돕는 것", "사람이 할 일"])
# 네 열의 이름을 관제 기능, 조항, 관제가 돕는 것, 사람이 할 일로 지정합니다.
FOLDER = os.path.join("safety_note", "day22")
# 결과 CSV와 HTML을 저장할 폴더 경로를 safety_note/day22로 만듭니다.

print(f"조항표: {len(articles)} 개 조항")
# 조항표의 행 수를 세어 조항이 몇 개인지 출력합니다.

law_map = funcs.merge(articles, on="조항", how="left")
# 기능표와 조항표를 조항 열 기준으로 붙입니다. how="left"라서 기능표의 줄은 모두 남고, 짝이 없으면 제목·의무 주체가 빈 칸(NaN)이 됩니다.
print(law_map[["관제 기능", "조항", "제목", "의무 주체"]].to_string(index=False))
# 붙인 결과에서 관제 기능, 조항, 제목, 의무 주체만 골라 행 번호 없이 출력합니다.

no_title = law_map[law_map["제목"].isna()]
# 제목이 빈 칸(NaN)인 행만 고릅니다. 조항표에 없는 조항을 근거로 쓴 기능입니다.
missing_basis = list(zip(no_title["관제 기능"], no_title["조항"]))
# 그 기능의 이름과 조항을 (기능, 조항) 짝으로 묶어 출력 예와 같은 리스트로 만듭니다.
print("조항표에 없는 근거:", missing_basis)
# 조항표에 없는 근거 목록을 출력합니다.

no_action = law_map[law_map["사람이 할 일"] == ""]["관제 기능"].tolist()
# 사람이 할 일이 빈 칸("")인 행만 고른 뒤, 관제 기능 이름만 리스트로 꺼냅니다.
print("사람이 할 일이 빈 기능:", no_action)
# 사람이 할 일이 빠진 기능 목록을 출력합니다.

owner_count = law_map.groupby("의무 주체").size().to_dict()
# 의무 주체별로 기능이 몇 개인지 셉니다. 의무 주체가 빈 칸인 기능은 집계에서 빠집니다.
print("의무 주체별:", owner_count)
# 의무 주체별 기능 수를 딕셔너리로 출력합니다.

os.makedirs(FOLDER, exist_ok=True)
# 결과 파일을 저장할 폴더가 없으면 만들고, 이미 있으면 그대로 둡니다.
csv_path = os.path.join(FOLDER, "law_map.csv")
# 대응표 CSV를 저장할 전체 경로를 만듭니다.
law_map.to_csv(csv_path, index=False, encoding="utf-8-sig")
# 붙인 대응표를 law_map.csv로 저장합니다. index=False는 행 번호를 파일에 넣지 않습니다.

done_count = int(((~law_map["제목"].isna()) & (law_map["사람이 할 일"] != "")).sum())
# 제목도 있고 사람이 할 일도 있는 기능을 완성된 기능으로 세어 정수로 바꿉니다.
missing_articles = no_title["조항"].tolist()
# 관리자 보고에 넣을, 조항표에 없는 조항 이름만 리스트로 꺼냅니다.
print("[관리자 보고]")
# 관리자 보고 제목을 출력합니다.
print(f"관제 기능 {len(law_map)}개 중 {done_count}개는 근거와 할 일이 모두 정리됐다.")
# 전체 기능 수와 완성된 기능 수를 첫째 줄로 출력합니다.
print(f"{missing_articles}은 원문을 확인해 조항표에 추가하고, {no_action}은 담당자를 정한다.")
# 고칠 곳 두 가지를 둘째 줄로 출력합니다.

show = law_map[["관제 기능", "조항", "의무 주체", "관제가 돕는 것", "사람이 할 일"]].copy()
# 그림에 넣을 다섯 열만 복사합니다. 저장된 그림과 같은 열 순서입니다.
show["의무 주체"] = show["의무 주체"].fillna("(조항표에 없음)")
# 조항표에 없어 의무 주체가 빈 칸인 곳을 "(조항표에 없음)"으로 채워 그림에서 바로 보이게 합니다.

row_colors = []
# 표의 각 행 배경색을 담을 빈 리스트입니다.
for i in range(len(law_map)):
# 대응표의 행을 위에서부터 하나씩 확인합니다.
    title_empty = pd.isna(law_map.loc[i, "제목"])
    # 현재 행의 제목이 빈 칸인지 확인합니다. 빈 칸이면 조항표에 없는 근거입니다.
    action_empty = law_map.loc[i, "사람이 할 일"] == ""
    # 현재 행의 사람이 할 일이 빈 칸인지 확인합니다.
    if title_empty or action_empty:
    # 근거를 다시 확인해야 하거나 담당자를 정해야 하는 행인지 봅니다.
        row_colors.append("#F4C7C3")
        # 고칠 행은 연한 빨간색으로 칠합니다.
    else:
    # 근거와 할 일이 모두 정리된 행입니다.
        row_colors.append("#FFFFFF")
        # 완성된 행은 흰색으로 둡니다.
cell_colors = [row_colors for _ in show.columns]
# 모든 열에 같은 행 색을 적용하기 위해 열 개수만큼 색 목록을 반복합니다.

fig = go.Figure(
# plotly 그림 객체를 만듭니다.
    data=[
    # 그림 안에 넣을 데이터 목록을 시작합니다.
        go.Table(
        # 대응표를 표 형태로 그립니다.
            header=dict(
            # 표의 머리글 모양을 정합니다.
                values=list(show.columns),
                # 머리글에 그림용 표의 열 이름을 넣습니다.
                fill_color="#33395C",
                # 머리글 배경색을 진한 남색으로 칠합니다.
                font=dict(color="white", size=13),
                # 머리글 글자를 흰색, 크기 13으로 정합니다.
                align="left",
                # 머리글 글자를 왼쪽 정렬합니다.
            ),
            # 머리글 설정을 마칩니다.
            columnwidth=[1.6, 1.6, 1.3, 2.2, 1.8],
            # 기능·조항·의무 주체·돕는 것·할 일 열이 잘리지 않도록 너비를 나눕니다.
            cells=dict(
            # 표 본문 칸의 모양을 정합니다.
                values=[show[col] for col in show.columns],
                # 각 열의 값을 위에서 아래 순서로 넣습니다.
                fill_color=cell_colors,
                # 고칠 행은 빨간색, 완성된 행은 흰색으로 본문 칸을 칠합니다.
                align="left",
                # 본문 글자를 왼쪽 정렬합니다.
                height=32,
                # 각 행의 높이를 32로 정해 여덟 기능이 한눈에 보이게 합니다.
            ),
            # 본문 칸 설정을 마칩니다.
        )
        # Table 객체 생성을 마칩니다.
    ]
    # data 목록을 닫습니다.
)
# Figure 생성을 마칩니다.

fig.update_layout(title="법령 근거와 관제 기능 대응표 (빨간 행은 고칠 곳)", width=1100, height=420)
# 그림 제목과 가로·세로 크기를 지정해 표의 모든 열이 보이게 합니다.

html_path = os.path.join(FOLDER, "c1_law_map.html")
# 결과 그림을 저장할 HTML 파일 경로를 만듭니다.
fig.write_html(html_path)
# 그린 표를 safety_note/day22/c1_law_map.html 파일로 저장합니다. 창은 띄우지 않습니다.

opinion = "난간 밖 신체 감지는 안전보건규칙 제42조가 조항표에 없어 원문을 확인해야 하고, 재해 영상 보존은 사람이 할 일이 비어 있어 담당자를 정해야 한다."
# 문서 2절에 넣을 내 판단 한 문장을 만듭니다. 고칠 곳 두 가지를 함께 적습니다.
add_section(2, "확정", table=show, fig=fig, opinion=opinion)
# 오늘 문서 2절에 표, 그림, 판단 문장을 확정으로 넣습니다.
