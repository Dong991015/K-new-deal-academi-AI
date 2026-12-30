import os
# 결과 폴더를 만들고 파일 경로를 이어 붙이기 위해 os 모듈을 불러옵니다.
import pandas as pd
# 영상 요청 CSV를 읽고, 날짜를 계산하고, 표를 저장하기 위해 pandas를 불러옵니다.
import plotly.graph_objects as go
# 검토 결과를 HTML 표 그림으로 그리기 위해 plotly를 불러옵니다.
from daily_report import add_section
# 오늘 문서 4절에 확정 결과를 넣기 위해 add_section 함수를 불러옵니다.

# 주어진 데이터
# 아래는 영상 요청 기록과 결과 저장 폴더입니다.
reqs = pd.read_csv("data/video_requests.csv", encoding="utf-8-sig", parse_dates=["요청일"])
# CSV를 읽고, 요청일을 날짜 계산이 가능한 형식으로 바꿉니다. utf-8-sig는 한글이 깨지지 않게 합니다.
FOLDER = os.path.join("safety_note", "day22")
# 결과 CSV와 HTML을 저장할 폴더 경로를 safety_note/day22로 만듭니다.
DAYS = 10
# 본인 열람 요청을 처리해야 하는 기한 일수입니다. 요청일에서 10일 뒤를 기한으로 봅니다.

# 여기에 코드를 작성하세요
# 아래부터 검토 규칙 함수, 요청별 판정, 출력, 제공 기록 저장, 표 그림 저장을 진행합니다.


def judge_request(row):
# 요청 한 건을 받아 검토 규칙을 위에서부터 차례로 적용하고, (판정, 조건)을 돌려주는 함수입니다.
    purpose = str(row["목적"])
    # 현재 요청의 목적을 글자로 꺼냅니다. 목적 안에 특정 단어가 있는지 보기 위해서입니다.
    if "근태" in purpose or "징계" in purpose:
    # 목적에 "근태" 또는 "징계"가 있으면 설치 목적(안전) 밖의 이용입니다. 이 규칙은 다른 조건보다 먼저 봅니다.
        return "거절", "설치 목적(안전) 밖 이용"
        # 거절과 거절 사유를 돌려주고 함수를 끝냅니다. return을 만나면 아래 규칙은 보지 않습니다.
    if row["본인 영상"] == "Y":
    # 거절이 아니고, 요청자가 영상에 찍힌 본인이면 본인 열람입니다.
        return "허용", "본인 열람, 다른 사람은 가림"
        # 허용과 본인 열람 조건을 돌려주고 함수를 끝냅니다.
    if row["법적 근거"] == "Y":
    # 본인 영상이 아니고, 수사·조사처럼 법적 근거가 있으면 허용입니다.
        return "허용", "근거 문서 확인, 필요한 시간·카메라만"
        # 허용과 법적 근거 제공 조건을 돌려주고 함수를 끝냅니다.
    if row["동의"] == "Y" or row["비식별"] == "Y":
    # 동의가 있거나 얼굴을 가린 비식별 영상이면 조건부로 줄 수 있습니다.
        return "조건부", "동의 범위 또는 가린 영상만"
        # 조건부와 제공 조건을 돌려주고 함수를 끝냅니다.
    return "보류", "개인정보 보호책임자 검토"
    # 위 규칙에 하나도 해당하지 않으면 바로 주지 않고 보류합니다.


def review_requests(table):
# 요청 표를 위에서부터 한 줄씩 읽어, 요청마다 판정과 조건을 차례로 적용하는 함수입니다.
    judgment_list = []
    # 요청마다 나온 판정을 순서대로 담을 빈 리스트입니다.
    condition_list = []
    # 요청마다 나온 조건을 순서대로 담을 빈 리스트입니다.
    for i in range(len(table)):
    # 표의 행 번호 0부터 마지막 행까지 하나씩 꺼내 판정합니다.
        row = table.loc[i]
        # 현재 행 번호의 요청 한 건을 꺼냅니다.
        judgment, condition = judge_request(row)
        # 검토 규칙 함수에 현재 요청을 넣어 판정과 조건을 받습니다.
        judgment_list.append(judgment)
        # 받은 판정을 판정 리스트에 넣습니다.
        condition_list.append(condition)
        # 받은 조건을 조건 리스트에 넣습니다.
    return judgment_list, condition_list
    # 모든 요청의 판정 리스트와 조건 리스트를 돌려줍니다.


judgment_list, condition_list = review_requests(reqs)
# 요청 8건에 검토 규칙을 적용해 판정 리스트와 조건 리스트를 받습니다.
reqs["판정"] = judgment_list
# 판정 리스트를 표의 판정 열로 붙입니다.
reqs["조건"] = condition_list
# 조건 리스트를 표의 조건 열로 붙입니다.

for i in range(len(reqs)):
# 판정이 끝난 요청을 위에서부터 하나씩 출력합니다.
    req_id = reqs.loc[i, "요청ID"]
    # 현재 요청의 요청ID를 꺼냅니다.
    requester = reqs.loc[i, "요청자"]
    # 현재 요청의 요청자를 꺼냅니다.
    judgment = reqs.loc[i, "판정"]
    # 현재 요청의 판정을 꺼냅니다.
    condition = reqs.loc[i, "조건"]
    # 현재 요청의 조건을 꺼냅니다.
    if reqs.loc[i, "본인 영상"] == "Y":
    # 본인 영상 열람이면 처리 기한을 함께 보여 줘야 합니다.
        due = reqs.loc[i, "요청일"] + pd.Timedelta(days=DAYS)
        # 요청일에 10일을 더해 처리 기한을 계산합니다.
        due_text = due.strftime("%Y-%m-%d")
        # 기한을 2026-12-12처럼 날짜만 보이게 글자로 바꿉니다.
        print(f"{req_id} {requester}: {judgment} - {condition} / 기한 {due_text}")
        # 출력 예와 같이 본인 열람 줄에 기한을 붙여 출력합니다.
    else:
    # 본인 영상이 아니면 기한 없이 판정과 조건만 출력합니다.
        print(f"{req_id} {requester}: {judgment} - {condition}")
        # 출력 예와 같이 요청ID, 요청자, 판정, 조건을 한 줄로 출력합니다.

count_dict = {}
# 판정별 건수를 출력 예와 같은 순서로 담을 빈 딕셔너리입니다.
for name in ["허용", "조건부", "거절", "보류"]:
# 출력 예에 나온 판정 순서대로 건수를 셉니다.
    count_dict[name] = int((reqs["판정"] == name).sum())
    # 현재 판정과 같은 행이 몇 개인지 세어 정수로 저장합니다.
print("판정별:", count_dict)
# 판정별 건수를 딕셔너리로 출력합니다.

log = reqs[reqs["판정"].isin(["허용", "조건부"])][["요청ID", "요청자", "목적", "조건"]].copy()
# 허용과 조건부 건만 골라 제공 기록 대장에 넣을 네 열을 복사합니다. 거절과 보류는 대장에 넣지 않습니다.
os.makedirs(FOLDER, exist_ok=True)
# 결과 파일을 저장할 폴더가 없으면 만들고, 이미 있으면 그대로 둡니다.
log_path = os.path.join(FOLDER, "video_log.csv")
# 제공 기록 대장을 저장할 CSV 파일 경로를 만듭니다.
log.to_csv(log_path, index=False, encoding="utf-8-sig")
# 허용·조건부 6건을 video_log.csv로 저장합니다. index=False는 행 번호를 파일에 넣지 않습니다.
print(f"제공 기록 대장: {len(log)} 건 저장")
# 제공 기록 대장에 저장한 건수를 출력합니다.

hold_ids = reqs[reqs["판정"] == "보류"]["요청ID"].tolist()
# 판정이 보류인 요청ID만 리스트로 꺼냅니다.
print("개인정보 보호책임자 검토 필요:", hold_ids)
# 바로 줄 수 없어 책임자 검토가 필요한 요청 목록을 출력합니다.

show = reqs[["요청ID", "요청자", "목적", "판정", "조건"]].copy()
# 그림과 문서에 넣을 다섯 열만 복사합니다. 저장된 그림과 같은 열 순서입니다.
color = {"허용": "#E7F5EC", "조건부": "#FFF4E5", "거절": "#FFD6D6", "보류": "#F1F3F5"}
# 판정마다 행 배경색을 정합니다. 허용은 초록, 조건부는 주황, 거절은 빨강, 보류는 회색입니다.
row_colors = [color[judgment] for judgment in show["판정"]]
# 각 행의 판정을 보고 위에서 아래 순서로 행 색을 만듭니다.
cell_colors = [row_colors for _ in show.columns]
# 모든 열에 같은 행 색을 적용하기 위해 열 개수만큼 색 목록을 반복합니다.

fig = go.Figure(
# plotly 그림 객체를 만듭니다.
    data=[
    # 그림 안에 넣을 데이터 목록을 시작합니다.
        go.Table(
        # 검토 결과를 표 형태로 그립니다.
            header=dict(
            # 표의 머리글 모양을 정합니다.
                values=list(show.columns),
                # 머리글에 요청ID, 요청자, 목적, 판정, 조건 이름을 넣습니다.
                fill_color="#33395C",
                # 머리글 배경색을 진한 남색으로 칠합니다.
                font=dict(color="white", size=13),
                # 머리글 글자를 흰색, 크기 13으로 정합니다.
                align="left",
                # 머리글 글자를 왼쪽 정렬합니다.
            ),
            # 머리글 설정을 마칩니다.
            columnwidth=[70, 150, 170, 70, 230],
            # 목적과 조건 열이 잘리지 않도록 열 너비를 나눕니다.
            cells=dict(
            # 표 본문 칸의 모양을 정합니다.
                values=[show[col] for col in show.columns],
                # 각 열의 값을 위에서 아래 순서로 넣습니다.
                fill_color=cell_colors,
                # 판정에 따라 정한 행 색으로 본문 칸을 칠합니다.
                align="left",
                # 본문 글자를 왼쪽 정렬합니다.
                height=30,
                # 각 행의 높이를 30으로 정해 여덟 요청이 한눈에 보이게 합니다.
            ),
            # 본문 칸 설정을 마칩니다.
        )
        # Table 객체 생성을 마칩니다.
    ]
    # data 목록을 닫습니다.
)
# Figure 생성을 마칩니다.
fig.update_layout(title="영상 요청 검토 결과 - 허용·조건부는 제공 기록 대장에 남긴다", width=1000, height=470)
# 저장된 그림과 같은 제목과 크기를 지정해 여덟 요청이 한눈에 보이게 합니다.

html_path = os.path.join(FOLDER, "c4_video_review.html")
# 결과 그림을 저장할 HTML 파일 경로를 만듭니다.
fig.write_html(html_path)
# 그린 표를 safety_note/day22/c4_video_review.html 파일로 저장합니다. 창은 띄우지 않습니다.

opinion = "초록만 바로 줄 수 있다. 주황은 가리거나 동의 범위 안에서만 주고, 회색은 개인정보 보호책임자에게 묻는다."
# 문서 4절에 넣을 내 판단 한 문장을 만듭니다. 허용·조건부·보류를 어떻게 다룰지 적습니다.
add_section(4, "확정", table=show, fig=fig, opinion=opinion)
# 오늘 문서 4절에 표, 그림, 판단 문장을 확정으로 넣습니다.
