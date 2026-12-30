import os
# 결과 폴더를 만들고 파일 경로를 이어 붙이기 위해 os 모듈을 불러옵니다.
import pandas as pd
# 11월 경보 CSV를 읽고, 판정·구역별로 세고, 빈 칸을 찾기 위해 pandas를 불러옵니다.
import plotly.express as px
# 구역별 판정 건수를 묶음 막대그래프로 그리기 위해 plotly.express를 불러옵니다.
from daily_report import add_section
# 오늘 문서 3절에 확정 결과를 넣기 위해 add_section 함수를 불러옵니다.

# 주어진 데이터
# 아래는 11월 경보 기록과 결과 저장 폴더입니다.
df = pd.read_csv("data/alerts_nov.csv", encoding="utf-8-sig", parse_dates=["발생시각", "조치완료시각"])
# CSV를 읽고, 발생시각과 조치완료시각을 시간 계산이 가능한 날짜·시간 형식으로 바꿉니다. 조치완료시각이 빈 칸이면 결측값(NaT)이 됩니다.
FOLDER = os.path.join("safety_note", "day22")
# 결과 CSV와 HTML을 저장할 폴더 경로를 safety_note/day22로 만듭니다.

# 여기에 코드를 작성하세요
# 아래부터 판정 집계, 오탐 비율, 조치 완료율, 늦은 조치·미조치, 구역별 표, 그래프 저장을 진행합니다.

judge_count = df["판정"].value_counts()
# 판정 종류별로 경보가 몇 건인지 셉니다. 건수가 많은 판정이 앞에 옵니다.
print("판정별:", judge_count.to_dict())
# 출력 예와 같이 판정별 건수를 딕셔너리로 출력합니다.

real_n = int(judge_count.get("실제 위험", 0))
# 실제 위험 건수를 정수로 꺼냅니다. 없으면 0으로 둡니다.
false_n = int(judge_count.get("오탐", 0))
# 오탐 건수를 정수로 꺼냅니다. 없으면 0으로 둡니다.
hold_n = int(judge_count.get("판단 보류", 0) + judge_count.get("미확인", 0))
# 판단 보류와 미확인은 오탐 비율 분모에 넣지 않고, 따로 보고할 건수로 더합니다.
false_denom = real_n + false_n
# 오탐 비율의 분모는 실제 위험과 오탐만 더합니다. 판단이 끝난 경보만 보기 위해서입니다.
if false_denom == 0:
# 실제 위험과 오탐이 모두 없으면 비율을 계산할 수 없습니다.
    false_rate_text = "산출 불가"
    # 분모가 0이면 과제 안내에 따라 "산출 불가"로 표시합니다.
else:
# 실제 위험 또는 오탐이 1건 이상이면 비율을 계산할 수 있습니다.
    false_rate = false_n / false_denom * 100
    # 오탐 비율 = 오탐 / (실제 위험 + 오탐) × 100 입니다.
    false_rate_text = f"{false_rate:.1f}%"
    # 비율을 소수점 첫째 자리까지 보이게 글자로 만듭니다. 예: 28.6%
print(f"오탐 비율: {false_rate_text} / 판단 보류·미확인 {hold_n} 건은 따로")
# 오탐 비율과, 분모에서 뺀 판단 보류·미확인 건수를 한 줄로 출력합니다.

real = df[df["판정"] == "실제 위험"].copy()
# 판정이 "실제 위험"인 행만 골라 복사본을 만듭니다. 조치 완료율과 늦은 조치는 실제 위험만 봅니다.
done_n = int(real["조치완료시각"].notna().sum())
# 조치완료시각이 비어 있지 않은 실제 위험을 조치가 끝난 건으로 셉니다.
done_rate = done_n / real_n * 100
# 조치 완료율 = 조치가 끝난 실제 위험 / 실제 위험 × 100 입니다.
print(f"조치 완료율: {done_rate:.1f}% ({done_n}/{real_n})")
# 조치 완료율을 소수점 첫째 자리와 함께, 완료 건수/전체 건수로 출력합니다.

real["걸린 시간"] = (real["조치완료시각"] - real["발생시각"]).dt.total_seconds() / 3600
# 조치완료시각에서 발생시각을 뺀 초를 3600으로 나눠 시간 단위로 바꿉니다. 미조치는 결과가 빈 값입니다.
late_ids = real[real["걸린 시간"] > 24]["경보ID"].tolist()
# 걸린 시간이 24시간을 넘긴 실제 위험 경보의 ID만 리스트로 꺼냅니다. 미조치는 시간이 비어 있어 여기에 들어가지 않습니다.
open_ids = real[real["조치완료시각"].isna()]["경보ID"].tolist()
# 조치완료시각이 빈 칸인 실제 위험 경보의 ID만 리스트로 꺼냅니다. 이것이 미조치입니다.
print("24시간 초과:", late_ids, "/ 미조치:", open_ids)
# 24시간을 넘긴 경보 ID와 미조치 경보 ID를 출력 예와 같은 한 줄로 출력합니다.

real_by_zone = real.groupby("구역").size()
# 실제 위험 경보를 구역별로 묶어 각 구역의 건수를 셉니다.
open_by_zone = real[real["조치완료시각"].isna()].groupby("구역").size()
# 미조치 실제 위험을 구역별로 묶어 각 구역의 건수를 셉니다.
zone_table = pd.DataFrame({"실제 위험": real_by_zone, "미조치": open_by_zone})
# 구역별 실제 위험 수와 미조치 수를 한 표로 붙입니다. 미조치가 없는 구역은 빈 칸이 됩니다.
zone_table = zone_table.fillna(0).astype(int)
# 미조치가 없는 구역의 빈 칸을 0으로 채우고, 건수를 정수로 바꿉니다.
zone_table.index.name = "구역"
# 표의 행 이름 칸에 "구역"이라는 이름을 붙입니다.
zone_show = zone_table.reset_index()
# 구역 이름을 일반 열로 꺼내 출력 예와 같은 열 순서로 만듭니다.
print(zone_show.to_string(index=False))
# 행 번호 없이 구역별 실제 위험 수와 미조치 수를 출력합니다.

audit = df.groupby(["구역", "판정"]).size().reset_index(name="건수")
# 구역과 판정을 함께 묶어 건수를 셉니다. 힌트에 나온 groupby(["구역", "판정"]).size() 형태입니다.
os.makedirs(FOLDER, exist_ok=True)
# 결과 파일을 저장할 폴더가 없으면 만들고, 이미 있으면 그대로 둡니다.
csv_path = os.path.join(FOLDER, "alert_audit.csv")
# 구역×판정 건수를 저장할 CSV 파일 경로를 만듭니다.
audit.to_csv(csv_path, index=False, encoding="utf-8-sig")
# 구역×판정 건수를 alert_audit.csv로 저장합니다. index=False는 행 번호를 파일에 넣지 않습니다.

worst_zone = zone_table["미조치"].idxmax()
# 미조치 건수가 가장 많은 구역 이름을 찾습니다. 이 데이터에서는 C동 지게차 통로입니다.
print("[관리자 보고]")
# 관리자 보고 제목을 출력합니다.
print(f"11월 경보 {len(df)}건, 오탐 비율 {false_rate_text}, 실제 위험 조치 완료율 {done_rate:.1f}%.")
# 전체 경보 수와 비율 두 개를 첫째 줄로 출력합니다. 비율은 소수점 둘째 자리까지가 아니라 출력 예처럼 첫째 자리입니다.
print(f"미조치가 가장 많은 구역은 {worst_zone} - 조치 담당과 연락 경로를 점검한다.")
# 미조치가 가장 많은 구역과 고칠 곳을 둘째 줄로 출력합니다.
print("미조치·지연 기록은 그대로 남으므로 이번 달 안에 조치하고 결과를 기록한다.")
# 미조치와 지연 기록을 이번 달 안에 남기라는 셋째 줄을 출력합니다.

fig = px.bar(
# 구역마다 판정별 건수를 나란히 비교하는 묶음 막대그래프를 만듭니다.
    audit,
    # 그래프에 사용할 구역×판정 집계 표를 지정합니다.
    x="구역",
    # 가로축에 구역 이름을 둡니다.
    y="건수",
    # 세로축에 판정별 건수를 둡니다.
    color="판정",
    # 판정마다 막대 색을 다르게 칠합니다.
    barmode="group",
    # 같은 구역의 판정 막대를 겹치지 않고 나란히 놓습니다.
    text="건수",
    # 각 막대 위에 건수 숫자를 표시합니다.
    title=f"11월 구역별 경보 판정 - 오탐 {false_rate_text}, 조치 완료율 {done_rate:.1f}%",
    # 그래프 제목에 오탐 비율과 조치 완료율을 넣어 저장된 그림과 같게 합니다.
    color_discrete_map={
    # 저장된 그림과 같이 판정마다 색을 고정합니다.
        "실제 위험": "#E45756",
        # 실제 위험은 빨간색으로 칠해 가장 먼저 보이게 합니다.
        "오탐": "#B8BDC9",
        # 오탐은 회색으로 칠합니다. B동은 이 회색 막대가 더 깁니다.
        "판단 보류": "#F2C744",
        # 판단 보류는 노란색으로 칠합니다.
        "미확인": "#6B7280",
        # 미확인은 진한 회색으로 칠합니다.
    },
    # 판정별 색 지정을 마칩니다.
    category_orders={
    # 가로축과 범례 순서를 저장된 그림과 같게 고정합니다.
        "구역": ["A동 프레스", "B동 적재구역", "C동 지게차 통로", "D동 출하장"],
        # 구역을 A동, B동, C동, D동 순서로 둡니다.
        "판정": ["실제 위험", "오탐", "판단 보류", "미확인"],
        # 범례를 실제 위험, 오탐, 판단 보류, 미확인 순서로 둡니다.
    },
    # 축·범례 순서 지정을 마칩니다.
)
# 묶음 막대그래프 생성을 마칩니다.
fig.update_layout(xaxis_title="", yaxis_title="건수", legend_title="판정", width=900, height=450)
# 축 이름, 범례 제목, 그림 크기를 정해 네 구역이 한눈에 보이게 합니다.
fig.update_yaxes(dtick=1)
# 세로축 눈금을 1건 간격으로 두어 0부터 6까지 읽기 쉽게 합니다.

html_path = os.path.join(FOLDER, "c3_alert_audit.html")
# 결과 그림을 저장할 HTML 파일 경로를 만듭니다.
fig.write_html(html_path)
# 그린 묶음 막대그래프를 safety_note/day22/c3_alert_audit.html 파일로 저장합니다. 창은 띄우지 않습니다.

opinion = f"미조치가 가장 많은 구역은 {worst_zone}이므로 조치 담당과 연락 경로를 점검하고, 미조치·지연 기록은 이번 달 안에 조치해 남겨야 한다."
# 문서 3절에 넣을 내 판단 한 문장을 만듭니다. 미조치가 많은 구역과 이번 달 할 일을 함께 적습니다.
add_section(3, "확정", table=zone_show, fig=fig, opinion=opinion)
# 오늘 문서 3절에 구역별 표, 그림, 판단 문장을 확정으로 넣습니다.
