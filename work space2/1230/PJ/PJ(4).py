import os
# 결과 HTML을 저장할 폴더를 만들고 경로를 다루기 위해 os 모듈을 불러옵니다.
import pandas as pd
# 열람 요청 CSV를 표로 읽고 날짜를 계산하기 위해 pandas를 불러옵니다.
import plotly.express as px
# 상태별 건수를 막대그래프로 그리기 위해 plotly.express를 불러옵니다.
from daily_report import add_section
# 오늘 문서 4절에 초안을 넣기 위해 add_section 함수를 불러옵니다.

# 주어진 데이터
# 아래는 영상 열람 요청 기록과 판정에 쓸 기준값입니다.
df = pd.read_csv("data/view_requests.csv", encoding="utf-8-sig", parse_dates=["요청일", "처리일"])
# CSV를 읽고, 요청일과 처리일을 날짜 계산이 가능한 형식으로 바꿉니다. 처리일이 빈 칸이면 결측값(NaT)이 됩니다.
TODAY = pd.Timestamp("2026-12-21")                     # 기준일
# 미처리 요청의 기한이 지났는지 비교할 오늘 날짜입니다.
DAYS = 10                                              # 열람 처리 기한 (일)
# 요청일로부터 며칠 안에 처리해야 하는지 정한 기한 일수입니다.

# 여기에 코드를 작성하세요
# 아래부터 기한 계산, 상태 판정, 출력, 그래프 저장, 문서 4절 기록을 진행합니다.

df["기한"] = df["요청일"] + pd.Timedelta(days=DAYS)
# 각 요청의 기한을 요청일에서 10일 뒤로 계산해 새 열에 넣습니다.

status_list = []
# 요청마다 판정한 상태를 순서대로 담을 빈 리스트입니다.
for i in range(len(df)):
# 표의 행 번호 0부터 마지막 행까지 하나씩 꺼내 상태를 판정합니다.
    due_date = df.loc[i, "기한"]
    # 현재 요청의 기한 날짜를 꺼냅니다.
    done_date = df.loc[i, "처리일"]
    # 현재 요청의 처리일을 꺼냅니다. 아직 처리하지 않았으면 빈 값입니다.
    if pd.isna(done_date):
    # 처리일이 비어 있으면 아직 처리하지 않은 요청입니다.
        if TODAY > due_date:
        # 기준일이 기한보다 뒤이면 기한이 이미 지난 미처리 요청입니다.
            status_list.append("미처리·기한 지남")
            # 오늘 바로 처리해야 하는 상태로 리스트에 넣습니다.
        else:
        # 기준일이 기한과 같거나 이전이면 아직 기한이 남아 있습니다.
            status_list.append("미처리·기한 남음")
            # 기한 안에 처리하면 되는 미처리 상태로 리스트에 넣습니다.
    elif done_date <= due_date:
    # 처리일이 있고, 처리일이 기한과 같거나 이전이면 기한 안에 처리한 요청입니다.
        status_list.append("기한 내 처리")
        # 기한을 지킨 처리 상태로 리스트에 넣습니다.
    else:
    # 처리일이 기한보다 뒤이면 늦게 처리한 요청입니다.
        status_list.append("기한 넘겨 처리")
        # 기한을 넘긴 처리 상태로 리스트에 넣습니다.
df["상태"] = status_list
# 판정이 끝난 상태 리스트를 표의 상태 열로 붙입니다.

show = df[["요청ID", "요청자", "기한", "상태"]].copy()
# 출력 예에 맞춰 요청ID, 요청자, 기한, 상태 열만 복사합니다.
show["기한"] = show["기한"].dt.strftime("%Y-%m-%d")
# 기한을 2026-11-30처럼 날짜만 보이게 글자로 바꿉니다.
print(show.to_string(index=False))
# 행 번호 없이 요청별 기한과 상태를 표 형태로 출력합니다.

print(df["상태"].value_counts(sort=False).to_dict())
# 상태별 건수를 처음 나온 순서대로 세어 딕셔너리로 출력합니다.

today_ids = df[df["상태"] == "미처리·기한 지남"]["요청ID"].tolist()
# 상태가 "미처리·기한 지남"인 요청ID만 리스트로 꺼냅니다.
print("오늘 처리할 요청:", today_ids)
# 오늘 바로 처리해야 할 요청 목록을 출력합니다.

count_df = df["상태"].value_counts(sort=False).rename_axis("상태").reset_index(name="건수")
# 막대그래프에 넣기 위해 상태 이름과 건수를 열로 가진 표로 바꿉니다.
fig = px.bar(
# 상태별 요청 건수를 비교하는 막대그래프를 만듭니다.
    count_df,
    # 그래프에 사용할 상태별 집계 표를 지정합니다.
    x="상태",
    # 가로축에 상태 이름을 둡니다.
    y="건수",
    # 세로축에 상태별 건수를 둡니다.
    text="건수",
    # 각 막대 위에 건수 숫자를 표시합니다.
    title="영상 열람 요청 처리 기한 점검",
    # 그래프 제목을 지정합니다.
)
# 막대그래프 생성을 마칩니다.
fig.update_layout(xaxis_title="", yaxis_title="건수", width=900, height=450)
# 축 이름과 그림 크기를 정해 네 가지 상태가 한눈에 보이게 합니다.

os.makedirs("out", exist_ok=True)
# 결과 HTML을 저장할 out 폴더가 없으면 만듭니다.
fig.write_html("out/p4_view_deadline.html")
# 그린 막대그래프를 out/p4_view_deadline.html 파일로 저장합니다.

report = df[["요청ID", "요청자", "요청일", "처리일", "기한", "상태"]].copy()
# 문서 4절 표에 넣을 요청 기록과 판정 결과를 복사합니다.
report["요청일"] = report["요청일"].dt.strftime("%Y-%m-%d")
# 요청일을 날짜만 보이게 글자로 바꿉니다.
report["처리일"] = report["처리일"].dt.strftime("%Y-%m-%d")
# 처리일을 날짜만 보이게 글자로 바꿉니다. 빈 처리일은 빈 값으로 남습니다.
report["기한"] = report["기한"].dt.strftime("%Y-%m-%d")
# 기한을 날짜만 보이게 글자로 바꿉니다.
opinion = "R-02는 기한을 넘겨 처리했고, R-04는 미처리 상태로 기한이 지났으므로 오늘 바로 처리해야 한다."
# 문서 4절에 넣을 내 판단 한 문장을 만듭니다. 늦은 처리와 오늘 처리할 요청을 함께 적습니다.
add_section(4, "초안", table=report, fig=fig, opinion=opinion)
# 오늘 문서 4절에 표, 그림, 판단 문장을 초안으로 넣습니다.
