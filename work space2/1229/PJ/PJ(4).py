import os
# 폴더 생성 등 운영체제(파일 경로) 관련 기능을 쓰기 위해 os 모듈을 불러옵니다.
import pandas as pd
# 표 형태의 데이터(CSV)를 쉽게 다루기 위해 pandas 라이브러리를 pd라는 별명으로 불러옵니다.
import plotly.express as px
# 막대그래프 같은 대화형 차트를 그리기 위해 plotly.express를 px라는 별명으로 불러옵니다.
from daily_report import add_section
# daily_report.py 파일에 미리 만들어 둔 보고서 절 추가 함수(add_section)를 가져옵니다.

df = pd.read_csv("data/alert_trace.csv", encoding="utf-8-sig")
# data 폴더 안의 alert_trace.csv 파일을 한글이 깨지지 않게(utf-8-sig) 읽어 표(DataFrame)로 저장합니다.
time_cols = ["감지시각", "판정시각", "알림시각", "확인시각", "조치완료시각"]
# 날짜와 시간 데이터가 들어 있는 열 이름들을 리스트로 모아 둡니다.
segments = {"감지→알림": ("감지시각", "알림시각"), "알림→확인": ("알림시각", "확인시각"), "확인→조치": ("확인시각", "조치완료시각")}
# 시간을 잴 3개의 구간 이름과 각 구간의 (시작 시각 열, 끝 시각 열)을 딕셔너리로 정리합니다.

for col in time_cols:
    # time_cols 리스트에 있는 5개의 시각 열 이름을 하나씩 꺼내서 반복합니다.
    df[col] = pd.to_datetime(df[col])
    # 문자열로 저장된 시각 데이터를 시간 계산이 가능한 날짜·시간(datetime) 형식으로 변환합니다.

rows = []
# 구간별 계산 결과(구간명, 평균, 최대)를 차곡차곡 담아 둘 빈 리스트를 만듭니다.

for seg_name, (start_col, end_col) in segments.items():
    # segments 딕셔너리에서 구간 이름과 (시작 열, 끝 열)을 하나씩 꺼내 반복합니다.
    df[seg_name] = (df[end_col] - df[start_col]).dt.total_seconds()
    # 끝 시각에서 시작 시각을 뺀 시간 차이를 초(second) 단위 숫자로 바꾸어 새 열에 저장합니다.
    avg_sec = df[seg_name].mean()
    # 해당 구간 소요 시간의 평균값을 계산해 avg_sec 변수에 저장합니다.
    max_sec = df[seg_name].max()
    # 해당 구간 소요 시간 중 가장 오래 걸린 최댓값을 계산해 max_sec 변수에 저장합니다.
    print(f"{seg_name} 평균 {avg_sec:.1f}초 / 최대 {max_sec:.1f}초")
    # 구간 이름과 평균·최대 시간을 소수점 첫째 자리(.1f)까지 맞추어 화면에 출력합니다.
    rows.append({"구간": seg_name, "평균(초)": round(avg_sec, 1), "최대(초)": round(max_sec, 1)})
    # 나중에 표와 그래프를 만들기 위해 이번 구간의 결과를 딕셔너리로 묶어 rows 리스트에 추가합니다.

summary_df = pd.DataFrame(rows)
# 구간별 결과가 담긴 rows 리스트를 깔끔한 표 형태(DataFrame)로 변환합니다.

longest_idx = summary_df["평균(초)"].idxmax()
# summary_df의 '평균(초)' 열에서 값이 가장 큰 행의 위치(인덱스 번호)를 찾습니다.
longest_seg = summary_df.loc[longest_idx, "구간"]
# 가장 오래 걸린 행에서 '구간' 이름을 꺼내 longest_seg 변수에 저장합니다.
longest_avg = summary_df.loc[longest_idx, "평균(초)"]
# 가장 오래 걸린 행에서 '평균(초)' 값을 꺼내 longest_avg 변수에 저장합니다.

owner = "시스템" if longest_seg == "감지→알림" else "사람"
# 가장 오래 걸린 구간이 '감지→알림'이면 시스템, 나머지(알림→확인, 확인→조치)면 사람이 맡은 구간으로 판별합니다.
report_msg = f"[관리자 보고] 가장 오래 걸린 구간은 '{longest_seg}'(평균 {longest_avg:.1f}초)로 {owner}이 맡은 구간이다."
# 관리자 보고 문구를 출력 예 형식에 맞추어 문자열로 만듭니다.
print(report_msg)
# 완성된 관리자 보고 문구를 화면에 출력합니다.

fig = px.bar(summary_df, x="구간", y="평균(초)", text="평균(초)", title="경보 구간별 평균 소요 시간(초)")
# x축을 구간, y축을 평균(초)으로 하고 막대 위에 수치가 표시되는 막대그래프를 생성합니다.
fig.update_traces(texttemplate="%{text:.1f}초", textposition="outside")
# 막대 위에 표시되는 숫자를 '소수점 첫째 자리 + 초' 형식으로 바꾸고 막대 바깥 위쪽에 배치합니다.

os.makedirs("output", exist_ok=True)
# 그래프 파일을 저장할 output 폴더를 만들며, 이미 폴더가 있어도 오류가 나지 않게 합니다.
fig.write_html("output/alert_trace_chart.html")
# 완성된 막대그래프를 웹 브라우저에서 열어 볼 수 있는 HTML 파일로 저장합니다.

add_section(5, "초안", table=summary_df, fig=fig, opinion=report_msg)
# daily_report.py의 5절('경보 확인 시간 점검')에 초안 상태로 요약 표, 그래프, 관리자 보고 문구를 저장합니다.