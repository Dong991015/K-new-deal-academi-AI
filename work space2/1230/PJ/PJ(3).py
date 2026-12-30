import os
# 결과 HTML을 저장할 폴더를 만들고 경로를 다루기 위해 os 모듈을 불러옵니다.
import pandas as pd
# 경보 기록을 표(DataFrame)로 읽고 조건으로 행을 고르기 위해 pandas를 불러옵니다.
import plotly.express as px
# 구역별 실제 위험 건수를 막대그래프로 그리기 위해 plotly.express를 불러옵니다.
from daily_report import add_section
# 오늘 문서 3절에 초안을 넣기 위해 add_section 함수를 불러옵니다.

# 주어진 데이터
# 아래는 11월 경보 기록과 판정에 쓸 기준값입니다.
df = pd.read_csv("data/alerts_nov.csv", encoding="utf-8-sig", parse_dates=["발생시각", "조치완료시각"])
# CSV를 읽고, 발생시각과 조치완료시각을 시간 계산이 가능한 날짜·시간 형식으로 바꿉니다.
LIMIT_HOURS = 24                                       # 조치 기한 (시간)
# 조치가 이 시간(24시간)을 넘기면 늦은 조치로 봅니다.
REVIEW_COUNT = 3                                       # 위험성평가 재검토 기준 (건)
# 실제 위험이 이 건수(3건) 이상인 구역은 위험성평가 재검토 대상으로 봅니다.

# 여기에 코드를 작성하세요
# 아래부터 판정 집계, 늦은 조치·미조치 찾기, 구역별 집계, 저장을 진행합니다.

print(df.groupby("판정", sort=False).size().to_dict())
# 판정 종류별로 경보가 몇 건인지 세어 딕셔너리로 출력합니다.

real = df[df["판정"] == "실제 위험"].copy()
# 판정이 "실제 위험"인 행만 골라 복사본을 만듭니다. 오탐·보류·미확인은 조치 시간 계산에서 뺍니다.
real["걸린 시간"] = ((real["조치완료시각"] - real["발생시각"]).dt.total_seconds() / 3600).round(1)
# 조치완료시각에서 발생시각을 뺀 초를 3600으로 나눠 시간 단위로 바꾸고, 소수 첫째 자리로 반올림해 새 열에 넣습니다.

late = real[real["걸린 시간"] > LIMIT_HOURS]
# 걸린 시간이 24시간을 넘긴 실제 위험 경보만 고릅니다. 미조치는 시간이 비어 있어 여기에 들어가지 않습니다.
late_list = [(alert_id, float(hours)) for alert_id, hours in zip(late["경보ID"], late["걸린 시간"])]
# 늦은 경보의 ID와 걸린 시간을 (ID, 시간) 짝으로 묶어 출력 예와 같은 리스트로 만듭니다.
print("24시간 초과:", late_list)
# 24시간을 넘긴 경보 ID와 걸린 시간을 출력합니다.

open_ids = real[real["조치완료시각"].isna()]["경보ID"].tolist()
# 조치완료시각이 빈 칸(isna)인 실제 위험 경보의 ID만 리스트로 꺼냅니다.
print("미조치:", open_ids)
# 아직 조치하지 않은 경보 ID를 출력합니다.

zone_count = real.groupby("구역").size()
# 실제 위험 경보를 구역별로 묶어 각 구역의 건수를 셉니다.
print(zone_count.to_dict())
# 구역별 실제 위험 건수를 딕셔너리로 출력합니다.
review_zones = zone_count[zone_count >= REVIEW_COUNT].index.tolist()
# 실제 위험이 3건 이상인 구역 이름만 리스트로 꺼냅니다.
print("위험성평가 재검토 대상:", review_zones)
# 위험성평가를 다시 봐야 할 구역 목록을 출력합니다.

zone_df = zone_count.reset_index(name="실제 위험 수")
# 막대그래프에 넣기 위해 구역 이름과 건수를 열로 가진 표로 바꿉니다.
fig = px.bar(
# 구역별 실제 위험 건수를 비교하는 막대그래프를 만듭니다.
    zone_df,
    # 그래프에 사용할 구역별 집계 표를 지정합니다.
    x="구역",
    # 가로축에 구역 이름을 둡니다.
    y="실제 위험 수",
    # 세로축에 실제 위험 건수를 둡니다.
    text="실제 위험 수",
    # 각 막대 위에 건수 숫자를 표시합니다.
    title="구역별 실제 위험 경보 수 (재검토 기준 3건)",
    # 그래프 제목을 지정합니다.
)
# 막대그래프 생성을 마칩니다.
fig.update_layout(xaxis_title="", yaxis_title="실제 위험 수(건)", width=900, height=450)
# 축 이름과 그림 크기를 정해 네 구역이 한눈에 보이게 합니다.

os.makedirs("out", exist_ok=True)
# 결과 HTML을 저장할 out 폴더가 없으면 만듭니다.
fig.write_html("out/p3_open_alerts.html")
# 그린 막대그래프를 out/p3_open_alerts.html 파일로 저장합니다.

summary = real[["경보ID", "구역", "발생시각", "조치완료시각", "걸린 시간"]].copy()
# 문서 3절 표에 넣을 실제 위험 경보의 핵심 열만 복사합니다.
opinion = "실제 위험 15건 중 미조치 3건과 24시간 초과 2건이 남아 있고, A동 프레스·C동 지게차 통로·D동 출하장은 실제 위험이 3건 이상이라 위험성평가를 재검토해야 한다."
# 문서 3절에 넣을 내 판단 한 문장을 만듭니다. 미조치·늦은 조치·재검토 구역을 함께 적습니다.
add_section(3, "초안", table=summary, fig=fig, opinion=opinion)
# 오늘 문서 3절에 표, 그림, 판단 문장을 초안으로 넣습니다.
