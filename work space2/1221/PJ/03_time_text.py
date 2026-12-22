# 슬라이드 19. 실습 - 시각 변환과 표기 통일 (학생용)
#
# ■ 문제  모양이 섞인 시각과 흔들린 표기를 통일하고, 바꾸지 못한 기록은 따로 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - pd.to_datetime(errors='coerce', format='mixed')
#   - str.replace, str.upper, dt.hour
#   - df.loc[조건, 열] = 값, isna, value_counts
#
# ■ 할 일
#   ① 시각 열을 새로 만들고 바꾸지 못한 기록의 이벤트ID와 원래 값 출력
#   ② 구역의 빈칸을 지우고 대문자로 통일한 뒤 정리 전후 종류 수 출력
#   ③ '안전모미착용'을 '안전모 미착용'으로 고치고 고친 건수 출력
#   ④ 시각이 있는 기록에 시간대 열 추가 : 6시 이상 18시 미만은 '주간', 나머지는 '야간'
#   ⑤ 주간·야간 건수를 출력하고 합이 시각이 있는 행 수와 같은지 확인
#
# ■ 출력 예
#   ① 바꾸지 못한 기록: 3 건
#        이벤트ID                 발생시각
#   24   E0024                  확인중
#   102  E0097  2026-11-31 21:10:00
#   109  E0104                  NaN
#   ② 구역 종류: 10 → 4
#   ③ 고친 유형: 5 건
#   ④ 주간 96 / 야간 29
#   ⑤ 합계 확인: True 125
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import pandas as pd  # 표를 읽고 시각·글자를 정리하려고 pandas를 pd라는 짧은 이름으로 불러온다

# 주어진 데이터
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 한글이 깨지지 않게 읽고, 작업자번호 앞의 0이 사라지지 않게 글자로 읽는다

# ① 시각 열을 새로 만들고 바꾸지 못한 기록의 이벤트ID와 원래 값 출력
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 모양이 섞인 발생시각을 날짜·시간으로 바꾸고, 확인중·없는 날짜처럼 못 바꾼 값은 NaT로 둔다
failed_time = df["시각"].isna()  # isna는 시각이 비어 있으면 True라서, 변환에 실패한 행만 표시한다
print(f"① 바꾸지 못한 기록: {failed_time.sum()} 건")  # True를 1로 더해 실패한 건수를 세고, 출력 예와 같은 문장으로 보여 준다
print(df.loc[failed_time, ["이벤트ID", "발생시각"]])  # loc로 실패한 행만 고르고, 원래 글자를 확인할 이벤트ID와 발생시각만 출력한다

# ② 구역의 빈칸을 지우고 대문자로 통일한 뒤 정리 전후 종류 수 출력
zone_before = len(df["구역"].value_counts())  # value_counts는 구역마다 몇 건인지 세므로, 그 항목 수가 정리 전 표기 종류 수가 된다
df["구역"] = df["구역"].str.replace(" ", "").str.upper()  # replace로 가운데·앞뒤 빈칸을 지우고, upper로 a구역 같은 소문자를 A구역으로 맞춘다
zone_after = len(df["구역"].value_counts())  # 빈칸과 대소문자를 맞춘 뒤 다시 세어, 같은 구역이 몇 가지로 남았는지 확인한다
print(f"② 구역 종류: {zone_before} → {zone_after}")  # 정리 전후 종류 수를 화살표로 이어, 표기가 줄었는지 한 줄로 보여 준다

# ③ '안전모미착용'을 '안전모 미착용'으로 고치고 고친 건수 출력
helmet_typo = df["유형"] == "안전모미착용"  # 띄어쓰기가 빠진 유형만 True로 표시해, 고칠 행을 먼저 찾는다
fixed_count = helmet_typo.sum()  # True 개수를 더해, 고치기 전에 잘못된 표기가 몇 건인지 저장한다
df.loc[helmet_typo, "유형"] = "안전모 미착용"  # loc[조건, 열] = 값으로, 잘못된 유형만 올바른 띄어쓰기 표기로 바꾼다
print(f"③ 고친 유형: {fixed_count} 건")  # 실제로 바꾼 건수를 출력해, 유형 표기가 통일됐는지 확인한다

# ④ 시각이 있는 기록에 시간대 열 추가 : 6시 이상 18시 미만은 '주간', 나머지는 '야간'
has_time = ~df["시각"].isna()  # ~isna는 시각이 있는 행만 True라서, 변환 실패 행에는 시간대를 넣지 않게 한다
hour = df["시각"].dt.hour  # dt.hour는 시각에서 시(0~23)만 꺼내, 주간인지 야간인지 숫자로 비교할 수 있게 한다
is_day = has_time & (hour >= 6) & (hour < 18)  # 시각이 있고 6시 이상 18시 미만인 행만 주간으로 표시한다
is_night = has_time & ~is_day  # 시각은 있지만 주간이 아닌 나머지 행을 야간으로 표시한다
df.loc[is_day, "시간대"] = "주간"  # 주간 조건이 참인 행의 새 열에 '주간'을 넣는다
df.loc[is_night, "시간대"] = "야간"  # 야간 조건이 참인 행의 새 열에 '야간'을 넣는다

# ⑤ 주간·야간 건수를 출력하고 합이 시각이 있는 행 수와 같은지 확인
band_counts = df["시간대"].value_counts()  # value_counts는 주간·야간이 각각 몇 건인지 세어, 시간대별 건수를 한 번에 구한다
day_count = band_counts["주간"]  # 주간 건수만 꺼내, 출력 예의 앞 숫자에 넣는다
night_count = band_counts["야간"]  # 야간 건수만 꺼내, 출력 예의 뒤 숫자에 넣는다
print(f"④ 주간 {day_count} / 야간 {night_count}")  # 주간과 야간 건수를 한 줄로 보여 준다
time_count = has_time.sum()  # 시각이 있는 행 수를 세어, 주간+야간이 빠짐없이 들어갔는지 비교할 기준을 만든다
print(f"⑤ 합계 확인: {day_count + night_count == time_count} {time_count}")  # 두 시간대 합이 시각 있는 행 수와 같은지 True/False로 확인하고, 그 행 수도 함께 출력한다

print("--------------------------------")
#교수님 정답코드
import pandas as pd
# 주어진 데이터
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
bad = df[df["시각"].isna()]                            # 바꾸지 못한 행
print("① 바꾸지 못한 기록:", len(bad), "건")
print(bad[["이벤트ID", "발생시각"]])
before = df["구역"].nunique()
df["구역"] = df["구역"].str.replace(" ", "").str.upper()   # 빈칸 제거, 대문자
print("② 구역 종류:", before, "→", df["구역"].nunique())
target = df["유형"] == "안전모미착용"
df.loc[target, "유형"] = "안전모 미착용"               # 조건에 맞는 칸만
print("③ 고친 유형:", target.sum(), "건")
ok = df[df["시각"].notna()].copy()                     # 시각이 있는 행의 사본
hour = ok["시각"].dt.hour
ok["시간대"] = "야간"                                  # 먼저 모두 야간
ok.loc[(hour >= 6) & (hour < 18), "시간대"] = "주간"   # 낮 시간만 바꾼다
count = ok["시간대"].value_counts()
print("④ 주간", count["주간"], "/ 야간", count["야간"])
print("⑤ 합계 확인:", count.sum() == len(ok), count.sum())