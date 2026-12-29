import os
# 파일과 폴더 경로를 다루기 위한 표준 라이브러리입니다.
import pandas as pd
# 표(CSV) 데이터를 읽고 계산하기 위한 라이브러리입니다.
import plotly.express as px
# 꺾은선 그래프를 쉽게 그리기 위한 시각화 라이브러리입니다.
from daily_report import add_section
# 수업에서 제공하는 보고서(4절)에 결과와 그래프를 넣는 함수입니다.

# 주어진 데이터
df = pd.read_csv("data/zone_stay.csv", encoding="utf-8-sig")                # 검토 결과 = 관리자가 영상을 보고 정한 정답
# 한글이 깨지지 않게 UTF-8(BOM 포함) 인코딩으로 체류 기록 CSV 파일을 불러옵니다.
limits = [2, 4, 5, 6, 8, 10]
# 실험해 볼 경보 기준 시간(초) 6단계를 리스트로 정합니다.
FOLDER = os.path.join("safety_note", "day21")
# 결과 CSV와 HTML 파일을 저장할 폴더 경로를 만듭니다.

os.makedirs(FOLDER, exist_ok=True)
# 저장 폴더가 없으면 새로 만들고, 이미 있으면 오류 없이 넘어갑니다.

df["체류초"] = (pd.to_datetime(df["이탈시각"]) - pd.to_datetime(df["진입시각"])).dt.total_seconds()
# 이탈시각에서 진입시각을 빼서 각 기록의 체류 시간(초)을 계산해 새 열로 저장합니다.

rows = []
# 기준 시간별 실험 결과를 담을 빈 리스트를 만듭니다.

for limit in limits:
# 설정한 기준 시간(2, 4, 5, 6, 8, 10초)을 하나씩 꺼내 반복합니다.
    alert = df["체류초"] >= limit
    # 체류 시간이 기준 이상이면 True(경보 발생), 아니면 False인 조건을 만듭니다.
    hit = alert & (df["검토 결과"] == "위험")
    # 경보가 울렸고 실제 정답도 '위험'인 경우(정탐)를 찾습니다.
    false_alarm = alert & (df["검토 결과"] == "정상")
    # 경보가 울렸지만 실제 정답은 '정상'인 경우(오탐)를 찾습니다.
    miss = (~alert) & (df["검토 결과"] == "위험")
    # 경보가 안 울렸는데 실제 정답은 '위험'인 경우(미탐)를 찾습니다.
    status = "사용 가능" if miss.sum() == 0 else "제외"
    # 미탐이 0건이면 '사용 가능', 1건 이상이면 '제외'로 판정합니다.
    rows.append({
    # 한 기준에 대한 요약 지표를 딕셔너리 형태로 리스트에 추가합니다.
        "기준초": limit,
        # 현재 실험한 기준 시간(초)입니다.
        "경보": int(alert.sum()),
        # 총 경보 발생 건수입니다.
        "정탐": int(hit.sum()),
        # 정탐 건수입니다.
        "오탐": int(false_alarm.sum()),
        # 오탐 건수입니다.
        "미탐": int(miss.sum()),
        # 미탐 건수입니다.
        "상태": status,
        # 미탐 0건 여부에 따른 사용 가능/제외 상태입니다.
    })
    # 딕셔너리 추가를 마칩니다.
    print(f"기준 {limit}초 경보 {int(alert.sum())} 정탐 {int(hit.sum())} 오탐 {int(false_alarm.sum())} 미탐 {int(miss.sum())} {status}")
    # 출력 예시 형식에 맞춰 기준별 집계 결과를 콘솔에 출력합니다.

summary_df = pd.DataFrame(rows)
# 기준별 요약 리스트를 판다스 데이터프레임(표)으로 변환합니다.

usable_df = summary_df[summary_df["미탐"] == 0].sort_values("오탐")
# 미탐이 0건인 기준만 남긴 뒤, 오탐이 적은 순서대로 정렬합니다.
best = usable_df.iloc[0]
# 가장 좋은 기준(미탐 0건 중 오탐이 가장 적은 행)을 선택합니다.
best_limit = int(best["기준초"])
# 선택된 최적 기준 시간을 정수로 꺼냅니다.
print(f"선택: {best_limit}초 (오탐 {int(best['오탐'])}건, 미탐 {int(best['미탐'])}건)")
# 최종 선택된 기준과 오탐·미탐 건수를 출력합니다.

log_rows = []
# CSV로 저장할 기록별 판정 로그를 모을 리스트입니다.
for _, row in df.iterrows():
# 체류 기록 16건을 한 행씩 순회합니다.
    stay_sec = row["체류초"]
    # 해당 기록의 체류 시간(초)입니다.
    gt = row["검토 결과"]
    # 관리자가 정한 정답('정상' 또는 '위험')입니다.
    for limit in limits:
    # 6단계 기준마다 해당 기록이 어떤 판정에 속하는지 기록합니다.
        is_alert = stay_sec >= limit
        # 기준 이상이면 경보 발생입니다.
        if is_alert and gt == "위험":
        # 경보 + 위험이면 정탐입니다.
            판정 = "정탐"
            # 판정 이름을 '정탐'으로 지정합니다.
        elif is_alert and gt == "정상":
        # 경보 + 정상이면 오탐입니다.
            판정 = "오탐"
            # 판정 이름을 '오탐'으로 지정합니다.
        elif (not is_alert) and gt == "위험":
        # 미경보 + 위험이면 미탐입니다.
            판정 = "미탐"
            # 판정 이름을 '미탐'으로 지정합니다.
        else:
        # 미경보 + 정상이면 정상 통과입니다.
            판정 = "정상"
            # 판정 이름을 '정상'으로 지정합니다.
        log_rows.append({
        # 기록ID, 기준, 체류초, 정답, 판정 결과를 저장합니다.
            "기록ID": row["기록ID"],
            # 기록 식별자입니다.
            "기준초": limit,
            # 적용한 기준 시간입니다.
            "체류초": stay_sec,
            # 계산된 체류 시간입니다.
            "검토 결과": gt,
            # 관리자 검토 정답입니다.
            "판정": 판정,
            # 기준 적용 결과 판정입니다.
        })
        # 로그 항목 추가를 마칩니다.

stay_log_df = pd.DataFrame(log_rows)
# 기록별·기준별 판정 로그를 데이터프레임으로 만듭니다.
stay_log_path = os.path.join(FOLDER, "stay_log.csv")
# 오탐·미탐 실험 로그 CSV 저장 경로를 만듭니다.
stay_log_df.to_csv(stay_log_path, index=False, encoding="utf-8-sig")
# 행 번호(index)를 제외하고 한글이 깨지지 않게 CSV 파일로 저장합니다.

rem_false = df[(df["체류초"] >= best_limit) & (df["검토 결과"] == "정상")]
# 선택된 기준(5초)에서도 경보가 울리는 오탐 기록을 추출합니다.
for _, row in rem_false.iterrows():
# 남은 오탐 기록들을 출력합니다.
    print(f"남는 오탐: {row['기록ID']} {row['체류초']} 초 {row['메모']}")
    # 기록ID, 체류 시간, 메모를 출력 예시 형태로 보여줍니다.

opinion = "[관리자 보고] 허가된 점검처럼 오래 머무는 정상 작업은 시간 기준으로 거를 수 없어 작업 허가 목록과 함께 판정해야 한다."
# 시간 기준만으로는 해결할 수 없는 이유를 한 문장으로 정리합니다.
print(opinion)
# 관리자 보고 문장을 콘솔에 출력합니다.

plot_df = summary_df.melt(
# 넓은 형태의 요약표를 그래프용 긴 형태(기준초, 종류, 건수)로 변환합니다.
    id_vars="기준초",
    # 기준초 열은 그대로 유지합니다.
    value_vars=["오탐", "미탐"],
    # 선으로 비교할 두 항목(오탐, 미탐)을 선택합니다.
    var_name="종류",
    # 항목 이름을 담을 열 이름입니다.
    value_name="건수",
    # 건수 값을 담을 열 이름입니다.
)
# melt 변환을 마칩니다.

fig = px.line(
# 기준에 따른 오탐·미탐 추이를 보여주는 꺾은선 그래프를 생성합니다.
    plot_df,
    # 변환한 그래프용 데이터프레임입니다.
    x="기준초",
    # 가로축을 기준(초)으로 설정합니다.
    y="건수",
    # 세로축을 건수로 설정합니다.
    color="종류",
    # 오탐과 미탐을 색깔로 구분합니다.
    markers=True,
    # 각 기준점마다 점을 표시합니다.
    title="체류 기준에 따른 오탐·미탐",
    # 그래프 제목을 설정합니다.
)
# 그래프 생성을 마칩니다.

html_path = os.path.join(FOLDER, "c3_stay_experiment.html")
# 그래프 HTML 파일 저장 경로를 만듭니다.
fig.write_html(html_path)
# 인터랙티브 차트를 HTML 파일로 저장합니다.

add_section(4, "확정", table=summary_df, fig=fig, opinion=opinion)
# 보고서 4절(경보 기준 시간)에 요약표, 그래프, 관리자 판단을 '확정' 상태로 반영합니다.