import os
# 파일 경로를 다루거나 폴더를 만들기 위해 os 모듈을 불러옵니다.
import pandas as pd
# 표 형태(CSV) 데이터를 다루기 위해 pandas를 pd라는 별칭으로 불러옵니다.
import plotly.express as px
# 막대그래프 등 시각화를 쉽게 그리기 위해 plotly.express를 px로 불러옵니다.
from daily_report import add_section
# 보고서(report.html)에 섹션(절)을 추가하는 함수를 불러옵니다.

# 주어진 데이터
df = pd.read_csv("data/alert_trace.csv", encoding="utf-8-sig")
# 한글 깨짐을 막기 위해 utf-8-sig 인코딩으로 경보 로그 CSV 파일을 읽어 표(df)로 만듭니다.
LIMIT = 60                                             # 알림 후 60초 안에 확인
# 늦음 여부를 판정할 기준 시간(60초)을 상수로 저장합니다.
tests = [30, 60, 120]
# 기준을 바꿔 가며 비교해 볼 테스트 시간 목록(30초, 60초, 120초)입니다.

# 여기에 코드를 작성하세요
alert_time = pd.to_datetime(df["알림시각"])
# 문자열로 된 '알림시각' 열을 날짜·시간 계산이 가능한 datetime 형식으로 바꿉니다.
ack_time = pd.to_datetime(df["확인시각"])
# 문자열로 된 '확인시각' 열을 날짜·시간 계산이 가능한 datetime 형식으로 바꿉니다.
df["확인까지(초)"] = (ack_time - alert_time).dt.total_seconds()
# 확인시각에서 알림시각을 뺀 시간 차이를 초(실수) 단위로 계산해 새 열에 저장합니다.

for t in tests:
# tests에 들어 있는 30, 60, 120을 순서대로 꺼내 반복합니다.
    late_count = int((df["확인까지(초)"] > t).sum())
    # 기준 시간(t)을 초과한 행을 True/False로 구한 뒤 True의 개수(늦은 경보 수)를 정수로 셉니다.
    print(f"기준 {t}초 -> 늦은 경보 {late_count}건")
    # 기준별 늦은 경보 건수를 출력 예시 형식에 맞춰 화면에 출력합니다.

late = df[df["확인까지(초)"] > LIMIT].copy()
# 기본 기준(LIMIT=60초)보다 오래 걸린 경보 행만 골라 복사본(late)을 만듭니다.
for _, row in late.iterrows():
# 늦은 경보 표(late)를 한 행씩 꺼내 반복합니다(인덱스는 _로 무시).
    print(row["경보ID"], row["구역"], row["확인자"], row["확인까지(초)"])
    # 늦은 경보의 ID, 구역, 확인자, 걸린 초를 한 줄씩 출력합니다.

names = sorted(df["확인자"].unique())
# 전체 데이터에서 중복을 제거한 확인자 목록을 가나다순으로 정렬합니다.
by_person = {name: int((late["확인자"] == name).sum()) for name in names}
# 0건인 확인자도 포함해 확인자별 늦은 경보 건수를 딕셔너리로 만듭니다.
print("확인자별 늦은 건수:", by_person)
# 확인자별 늦은 건수 딕셔너리를 출력합니다.

total_count = len(df)
# 전체 경보 건수를 구합니다.
late_60_count = len(late)
# 60초 기준 늦은 경보 건수를 구합니다.
late_ratio = round(late_60_count / total_count * 100)
# 전체 대비 늦은 경보 비율을 백분율로 계산해 반올림합니다.
top_person = max(by_person, key=by_person.get)
# 늦은 건수가 가장 많은 확인자 이름을 찾습니다.
opinion = (
# 관리자 보고용 한 문장(내 판단)을 만듭니다.
    f"{total_count}건 중 {late_60_count}건({late_ratio}%)이 {LIMIT}초를 넘겨 확인됐다. "
    # 전체 건수, 늦은 건수, 비율을 문장에 넣습니다.
    f"늦은 건은 모두 {top_person} 근무 시간이라 그 시간대의 알림 수신 방식을 점검한다."
    # 최다 발생 확인자와 점검 방향을 덧붙입니다.
)
print(f"[관리자 보고] {opinion}")
# 콘솔에 관리자 보고 문구를 출력합니다.

df["판정"] = df["확인까지(초)"].apply(lambda s: "늦음" if s > LIMIT else "기준 이내")
# 그래프 범례와 색상에 쓸 '판정' 열을 만듭니다(60초 초과면 '늦음', 아니면 '기준 이내').

fig = px.bar(
# 경보별 확인 소요 시간을 비교하는 막대그래프를 생성합니다.
    df,
    # 사용할 데이터프레임을 지정합니다.
    x="경보ID",
    # 가로축(x)에 경보ID를 배치합니다.
    y="확인까지(초)",
    # 세로축(y)에 확인까지 걸린 초를 배치합니다.
    color="판정",
    # '판정' 값에 따라 막대 색을 나눕니다.
    text="확인까지(초)",
    # 각 막대 위에 걸린 초 숫자를 표시합니다.
    title=f"알림 후 확인까지 걸린 시간 (기준 {LIMIT}초)",
    # 그래프 제목을 설정합니다.
    color_discrete_map={"기준 이내": "#5D77FB", "늦음": "#D62728"},
    # 기준 이내는 파란색, 늦음은 빨간색으로 고정합니다.
)
fig.add_hline(y=LIMIT, line_dash="dash", line_color="#1D3557")
# 기준선(60초)을 점선 가로선으로 추가합니다.
fig.update_traces(texttemplate="%{text:.0f}", textposition="inside")
# 막대 내부에 소수점 없이 정수 형태로 숫자를 표시합니다.

os.makedirs("out", exist_ok=True)
# 저장할 out 폴더가 없으면 자동으로 생성합니다.
fig.write_html("out/c1_late_alerts.html")
# 완성된 그래프를 out/c1_late_alerts.html 파일로 저장합니다.

summary_table = df.loc[late.index, ["경보ID", "구역", "확인자", "확인까지(초)"]].copy()
# 보고서 5절 표에 넣을 늦은 경보 요약 테이블을 만듭니다.
add_section(5, "확정", table=summary_table, fig=fig, opinion=opinion)
# daily_report.py의 5절(경보 확인 시간 점검)을 '확정' 상태로 표·그림·판단과 함께 저장합니다.