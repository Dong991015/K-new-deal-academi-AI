import os
import plotly.express as px
from daily_report import add_section

# 주어진 데이터
stays = [  # 위험구역 체류 기록 (초)
    {"사람": "작업자1", "진입": 3, "이탈": 5, "안전모": True},
    {"사람": "작업자2", "진입": 8, "이탈": 20, "안전모": False},
    {"사람": "작업자3", "진입": 12, "이탈": 14, "안전모": False},
    {"사람": "작업자1", "진입": 30, "이탈": 41, "안전모": True},
    {"사람": "작업자4", "진입": 35, "이탈": 39, "안전모": False},
    {"사람": "작업자2", "진입": 50, "이탈": 58, "안전모": False},
]
limits = [3, 5, 10]

# ① 기록마다 머문 시간(이탈 - 진입)을 계산해 출력
records = []
# 각 기록의 요약 정보를 담을 빈 리스트를 만듭니다.

for s in stays:
    # stays 리스트에 들어 있는 딕셔너리(기록)를 하나씩 꺼내 s에 담습니다.
    duration = s["이탈"] - s["진입"]
    # 이탈 시각에서 진입 시각을 빼서 머문 시간(초)을 계산합니다.
    helmet = s["안전모"]
    # 안전모 착용 여부(True / False)를 변수에 꺼내 둡니다.
    records.append({"사람": s["사람"], "체류": duration, "안전모": helmet})
    # 나중에 기준별 계산과 그래프에 쓰기 위해 가공한 기록을 저장합니다.
    print(f"{s['사람']} {duration}초 안전모 {helmet}")
    # 출력 예처럼 "작업자1 2초 안전모 True" 형태로 한 줄 출력합니다.

# ②, ③ 기준별 경보 목록/건수 및 놓친 미착용 건수 계산
summary_rows = []
# 그래프를 그리기 위해 기준별 요약 데이터를 모을 리스트입니다.
candidates = []
# "놓친 미착용이 1건 이하" 조건을 만족하는 기준들을 담을 리스트입니다.

for limit in limits:
    # 비교할 기준 시간(3, 5, 10)을 하나씩 꺼냅니다.
    alerts = []
    # 현재 기준에서 경보가 발생한 사람 이름을 모을 리스트입니다.
    missed = 0
    # 안전모 미착용인데 경보가 울리지 않은 횟수를 셀 변수입니다.

    for r in records:
        # 위에서 계산해 둔 체류 기록을 하나씩 확인합니다.
        if r["체류"] >= limit and not r["안전모"]:
            # 기준 시간 이상 머물렀고(>=) 안전모가 미착용(not True -> False)이면 경보 대상입니다.
            alerts.append(r["사람"])
            # 경보가 발생한 사람 이름을 리스트에 추가합니다.
        elif not r["안전모"]:
            # 경보 조건은 아니지만 안전모 미착용인 경우(= 시간이 부족해 놓친 기록)입니다.
            missed += 1
            # 놓친 미착용 건수를 1 증가시킵니다.

    alert_count = len(alerts)
    # 발생한 경보의 총 개수를 구합니다.
    print(f"기준 {limit}초: 경보 {alert_count}건 {alerts} / 놓친 미착용 {missed}건")
    # 기준별 경보 건수, 대상자 명단, 놓친 건수를 출력합니다.

    if missed <= 1:
        # 놓친 미착용이 1건 이하인 기준인지 확인합니다.
        candidates.append(limit)
        # 조건을 만족하는 기준을 후보 리스트에 넣습니다.

    summary_rows.append({"기준(초)": f"{limit}초", "구분": "경보", "건수": alert_count})
    # 막대그래프에서 경보 건수를 표시할 행 데이터를 추가합니다.
    summary_rows.append({"기준(초)": f"{limit}초", "구분": "놓친 미착용", "건수": missed})
    # 막대그래프에서 놓친 미착용 건수를 표시할 행 데이터를 추가합니다.

# ④ 놓친 수가 1 이하인 기준 중 가장 큰 값을 선택
selected_limit = max(candidates)
# 후보 기준들 중 가장 큰 값(여기서는 3)을 선택해 경보를 최소화하면서도 놓침을 줄입니다.
print(f"선택: {selected_limit}초")
# 선택한 기준 시간을 출력합니다.

# ⑤ 선택한 기준과 그 이유를 관리자 보고 한 줄로 출력
missed_at_selected = [row["건수"] for row in summary_rows if row["기준(초)"] == f"{selected_limit}초" and row["구분"] == "놓친 미착용"][0]
# 선택한 기준에서의 놓친 미착용 건수(1건)를 가져옵니다.
opinion = f"체류 {selected_limit}초 기준은 잠깐 지나간 {missed_at_selected}건만 빼고 미착용 체류를 모두 경보로 잡는다."
# 보고서 4절에 들어갈 '내 판단' 한 문장을 만듭니다.
print(f"[관리자 보고] {opinion}")
# 출력 예와 같은 형식으로 관리자 보고 한 줄을 출력합니다.

# ⑥ 결과를 그려 out/p1_stay_limit.html로 저장하고, 문서 4절에 초안으로 넣기
os.makedirs("out", exist_ok=True)
# out 폴더가 없으면 자동으로 생성합니다(이미 있으면 오류 없이 넘어감).

fig = px.bar(
    summary_rows,
    x="기준(초)",
    y="건수",
    color="구분",
    barmode="group",
    title="체류 기준별 경보 건수 및 놓친 미착용 건수",
)
# 기준별로 경보 건수와 놓친 미착용 건수를 나란히 비교하는 묶음 막대그래프를 만듭니다.

fig.write_html("out/p1_stay_limit.html")
# 완성된 그래프를 HTML 파일로 저장합니다.

add_section(no=4, stage="초안", table=None, fig=fig, opinion=opinion)
# daily_report.py의 4절("경보 기준 시간")에 그래프와 내 판단을 초안으로 저장합니다.