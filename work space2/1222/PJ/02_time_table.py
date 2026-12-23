# 슬라이드 13. 실습 - 시간대별·요일별 집계 (학생용)
#
# ■ 문제  0건인 시간까지 포함한 시간대 표와 요일별 하루 평균을 만들어 이벤트가 몰리는 때를 찾는다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - dt.hour, dt.dayofweek, dt.normalize
#   - groupby, size, reindex(fill_value=0), nunique
#   - nlargest, iterrows, for문
#
# ■ 할 일
#   ① 0~23시 건수 표를 만들고 0건인 시간 목록 출력
#   ② 건수가 많은 시간 3개 출력
#   ③ 요일별 건수와 기록된 날짜 수를 구해 하루 평균 계산
#   ④ 월~금 순서로 한 줄씩 출력
#   ⑤ 0건인 시간을 '안전한 시간'이라고 말할 수 없는 이유 출력
#
# ■ 출력 예
#   0건인 시간: [0, 2, 3, 4, 5, 12, 18]
#   14시: 14건
#   11시: 11건
#   13시: 11건
#   월요일: 25건, 2일, 하루 평균 12.5건
#   화요일: 24건, 2일, 하루 평균 12.0건
#   수요일: 19건, 2일, 하루 평균 9.5건
#   목요일: 28건, 2일, 하루 평균 14.0건
#   금요일: 21건, 2일, 하루 평균 10.5건
#   정리: 0건은 사고가 없었다는 뜻일 수도, 작업이나 카메라가 멈췄다는 뜻일 수도 있다.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import pandas as pd

# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])

# ① 0~23시 건수 표를 만들고 0건인 시간 목록 출력
df["시간"] = df["시각"].dt.hour  # dt.hour로 시각에서 시(0~23)만 꺼내, 같은 시간대끼리 묶을 기준 열을 만든다
hourly = df.groupby("시간").size()  # groupby와 size로 시간마다 이벤트가 몇 건인지 센다
hourly = hourly.reindex(range(24), fill_value=0)  # reindex로 0~23시를 모두 넣고, 기록이 없는 시간은 fill_value=0으로 0건을 채운다
hourly_table = hourly.rename("건수").reset_index()  # 시간 번호가 이름표에 있으므로, reset_index로 시간을 다시 열로 꺼내 표로 만든다
hourly_table.columns = ["시간", "건수"]  # 열 이름을 시간, 건수로 맞춰, 뒤에서 시간과 건수를 쉽게 고르게 한다

zero_hours = []  # 0건인 시간을 모아 출력 예처럼 목록으로 보여 주려고 빈 목록을 만든다
for _, row in hourly_table.iterrows():  # iterrows로 시간 표를 한 줄씩 읽어, 각 시간의 건수를 확인한다
    if row["건수"] == 0:  # 건수가 0이면 그 시간에는 기록이 없다는 뜻이므로, 목록에 넣을 시간만 고른다
        zero_hours.append(int(row["시간"]))  # 시간 숫자를 목록에 추가해, 나중에 [0, 2, 3, ...]처럼 출력할 수 있게 한다
print("0건인 시간:", zero_hours)  # 0건인 시간 목록을 출력해, 기록이 비어 있는 시간대를 한눈에 본다

# ② 건수가 많은 시간 3개 출력
top3 = hourly.nlargest(3).rename("건수").reset_index()  # nlargest(3)으로 건수가 많은 시간 3개를 고르고, 표로 바꿔 한 줄씩 읽게 한다
top3.columns = ["시간", "건수"]  # 열 이름을 시간, 건수로 맞춰, 출력할 때 시와 건수를 바로 꺼낸다
for _, row in top3.iterrows():  # iterrows로 많은 시간 3개를 위에서부터 한 줄씩 읽는다
    print(f"{int(row['시간'])}시: {int(row['건수'])}건")  # 출력 예와 같이 '14시: 14건' 형태로 시간과 건수를 보여 준다

# ③ 요일별 건수와 기록된 날짜 수를 구해 하루 평균 계산
df["요일"] = df["시각"].dt.dayofweek  # dt.dayofweek로 월=0, 화=1, ..., 일=6 숫자를 꺼내, 요일별로 묶을 기준을 만든다
df["날짜"] = df["시각"].dt.normalize()  # dt.normalize로 시각에서 날짜만 남겨, 같은 날의 여러 기록을 하루로 셀 수 있게 한다
counts = df.groupby("요일").size()  # groupby와 size로 요일마다 이벤트가 몇 건인지 센다
days = df.groupby("요일")["날짜"].nunique()  # nunique로 요일마다 서로 다른 날짜가 며칠인지 세어, 같은 날을 두 번 세지 않는다
average = counts / days  # 요일 건수를 그 요일의 날짜 수로 나눠, 하루 평균 건수를 구한다

# ④ 월~금 순서로 한 줄씩 출력
weekday_table = pd.DataFrame({"건수": counts, "일수": days, "하루평균": average})  # 건수, 날짜 수, 하루 평균을 한 표로 모아, 요일마다 한 줄로 읽게 한다
weekday_table = weekday_table.reindex(range(5))  # reindex(range(5))로 월=0부터 금=4까지 순서를 고정해, 월~금 순서로 출력한다
weekday_names = ["월요일", "화요일", "수요일", "목요일", "금요일"]  # 숫자 요일을 한글 이름으로 바꿔 출력하려고 월~금 이름을 준비한다
for i, row in weekday_table.iterrows():  # iterrows로 월~금 표를 한 줄씩 읽어, 요일마다 결과를 출력한다
    print(f"{weekday_names[i]}: {int(row['건수'])}건, {int(row['일수'])}일, 하루 평균 {row['하루평균']:.1f}건")  # 출력 예처럼 요일, 건수, 날짜 수, 하루 평균을 한 줄로 보여 준다

# ⑤ 0건인 시간을 '안전한 시간'이라고 말할 수 없는 이유 출력
print("정리: 0건은 사고가 없었다는 뜻일 수도, 작업이나 카메라가 멈췄다는 뜻일 수도 있다.")  # 0건이 안전의 증거가 아니라 기록이 없을 수도 있음을 한 줄로 적는다

print("==========================================")

df["시간"] = df["시각"].dt.hour
hourly = df.groupby("시간").size().reindex(range(24), fill_value=0)
print("0건인 시간:", list(hourly[hourly == 0].index))

for hour in hourly.nlargest(3).index:
    print(f"{hour}시: {hourly[hour]}건")

df["요일"] = df["시각"].dt.dayofweek
df["날짜"] = df["시각"].dt.normalize()
counts = df.groupby("요일").size()
days = df.groupby("요일")["날짜"].nunique()
average = counts / days

weekdays = ["월", "화", "수", "목", "금"]
for i in range(5):
    print(f"{weekdays[i]}요일: {counts[i]}건, {days[i]}일, 하루 평균 {average[i]:.1f}건")

print("정리: 0건은 사고가 없었다는 뜻일 수도, 작업이나 카메라가 멈췄다는 뜻일 수도 있다.")

print("==========================================")
# 교수님 정답코드
import pandas as pd 
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
hour = df.groupby(df["시각"].dt.hour).size()           # 시간대별 건수
full = hour.reindex(range(24), fill_value=0)           # 빠진 시간은 0
print("0건인 시간:", full[full == 0].index.tolist())
for h, n in full.nlargest(3).items():                  # 큰 값 3개
    print(f"{h}시: {n}건")
df["요일"] = df["시각"].dt.dayofweek                   # 월 0 ~ 일 6
df["날짜"] = df["시각"].dt.normalize()                 # 그날 0시
week = df.groupby("요일").agg(건수=("이벤트ID", "count"), 날수=("날짜", "nunique"))
week["하루평균"] = week["건수"] / week["날수"]
names = ["월", "화", "수", "목", "금", "토", "일"]
for d, row in week.iterrows():                         # 한 줄씩 꺼내기
    print(f"{names[d]}요일: {row['건수']:.0f}건, {row['날수']:.0f}일, 하루 평균 {row['하루평균']:.1f}건")
print("정리: 0건은 사고가 없었다는 뜻일 수도, 작업이나 카메라가 멈췄다는 뜻일 수도 있다.")