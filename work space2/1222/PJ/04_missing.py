# 슬라이드 23. 실습 - 빈칸마다 다른 처리와 근거 (학생용)
#
# ■ 문제  열마다 빈칸의 의미를 따져 채우기, 빼기, 그대로 두기를 정하고 근거를 함께 기록한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - isna, fillna, dropna(subset), notna
#   - pd.to_numeric(errors='coerce'), df.loc
#   - 리스트 append, pd.DataFrame, 함수
#
# ■ 할 일
#   ① 구역과 유형의 빈칸을 '구역 미상', '유형 미상'으로 채우기
#   ② 신뢰도를 숫자로 바꾸고 1보다 큰 값은 100으로 나누기, 빈칸은 채우지 않기
#   ③ 시각을 바꿀 수 없는 행은 따로 보관하고 본 표에서 빼기
#   ④ 항목, 처리, 건수, 근거를 표로 만들어 출력
#   ⑤ 신뢰도 빈칸을 0으로 채우면 평균이 어떻게 변하는지 비교해 출력
#
# ■ 출력 예
#          항목        처리  건수            근거
#   0   구역 빈칸     구역 미상   4       발생은 확실함
#   1   유형 빈칸     유형 미상   2       발생은 확실함
#   2  신뢰도 단위  100으로 나눔   2     퍼센트로 적힌 값
#   3  신뢰도 빈칸     그대로 둠   4  측정값을 지어내지 않음
#   4   시각 문제   본 표에서 뺌   3     시간대 분석 불가
#   5   번호 빈칸     그대로 둠  51   누구인지 확인 안 됨
#   행 수: 128 = 125 + 3
#   신뢰도 평균: 0.786 / 0으로 채우면: 0.762
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import pandas as pd  # 표를 읽고 빈칸을 찾고 채우거나 빼려고 pandas를 pd라는 짧은 이름으로 불러온다


def add_log(logs, item, action, count, reason):  # 처리 한 건을 기록 리스트에 넣는 함수를 만들어, 같은 모양의 기록을 반복해서 쌓는다
    logs.append({"항목": item, "처리": action, "건수": count, "근거": reason})  # append로 항목·처리·건수·근거를 한 줄 기록으로 리스트 끝에 붙인다


def fill_unknown_labels(df):  # 구역과 유형의 빈칸만 미상이라고 적는 함수를 만들어, 채우기와 건수 세기를 한곳에서 한다
    zone_count = df["구역"].isna().sum()  # isna는 빈칸이면 True라서, 채우기 전에 구역을 모르는 기록이 몇 건인지 센다
    type_count = df["유형"].isna().sum()  # 유형도 채우기 전에 빈칸 수를 세어, 나중에 처리 기록의 건수로 쓴다
    df["구역"] = df["구역"].fillna("구역 미상")  # fillna는 빈칸만 지정한 글자로 바꾸므로, 발생은 확실하고 장소만 모를 때 '구역 미상'을 넣는다
    df["유형"] = df["유형"].fillna("유형 미상")  # 유형 빈칸도 같은 이유로 '유형 미상'을 넣어, 행 자체는 남기고 모른다는 사실만 적는다
    return df, zone_count, type_count  # 채운 표와 두 빈칸 건수를 돌려주어, 이후 기록과 다음 처리에 이어서 쓴다


def convert_reliability(df):  # 신뢰도를 같은 단위의 숫자로 맞추는 함수를 만들어, 글자와 퍼센트 값을 한 번에 정리한다
    df["신뢰도"] = pd.to_numeric(df["신뢰도"], errors="coerce")  # to_numeric은 숫자를 숫자로 바꾸고, 미측정처럼 숫자가 아닌 값은 빈칸(NaN)으로 둔다
    percent_rows = df["신뢰도"] > 1  # 1보다 큰 값은 0~1 비율이 아니라 81처럼 퍼센트로 적힌 값이라서, 그 행만 True로 표시한다
    percent_count = percent_rows.sum()  # True를 1로 더해, 100으로 나눠야 하는 값이 몇 건인지 센다
    df.loc[percent_rows, "신뢰도"] = df.loc[percent_rows, "신뢰도"] / 100  # loc[조건, 열]로 퍼센트 값만 골라 100으로 나누어 0~1 비율과 단위를 맞춘다
    blank_count = df["신뢰도"].isna().sum()  # 원래 빈칸과 미측정이 빈칸이 된 수를 합쳐, 신뢰도를 그대로 둘 건수를 센다
    return df, percent_count, blank_count  # 단위를 맞춘 표와 나눈 건수, 빈칸 건수를 돌려준다


def split_invalid_time(df):  # 시각을 날짜로 바꿀 수 없는 행을 본 표에서 나누는 함수를 만든다
    df = df.copy()  # 원본을 바로 고치지 않도록 사본을 만들어, 시각 열을 새로 붙여도 이전 표를 망가뜨리지 않는다
    df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 모양이 섞인 발생시각을 날짜·시간으로 바꾸고, 확인중·없는 날짜는 빈 시각(NaT)으로 둔다
    invalid = df["시각"].isna()  # isna는 바꾸지 못한 시각이면 True라서, 본 표에서 뺄 행을 표시한다
    removed = df.loc[invalid].copy()  # loc로 시각 문제 행만 따로 보관해, 나중에 몇 건을 뺐는지 확인할 수 있게 한다
    kept = df.dropna(subset=["시각"])  # dropna(subset)은 시각 열만 보고 빈 행을 빼므로, 번호가 비어도 시각이 있으면 본 표에 남긴다
    kept = kept.loc[kept["시각"].notna()].copy()  # notna는 시각이 있는 행만 True라서, 본 표에 변환된 시각이 남은 기록만 다시 확인한다
    return kept, removed  # 시각이 있는 본 표와 따로 보관한 문제 행을 함께 돌려준다


def compare_reliability_mean(score):  # 신뢰도 빈칸을 그대로 둘 때와 0으로 채울 때 평균을 비교하는 함수를 만든다
    mean_keep = score.mean()  # mean은 기본적으로 빈칸을 빼고 평균을 내므로, 측정된 값만으로 평균을 구한다
    mean_zero = score.fillna(0).mean()  # 빈칸을 0으로 채운 뒤 평균을 내어, 없는 측정을 0으로 보면 평균이 얼마나 내려가는지 본다
    return mean_keep, mean_zero  # 두 평균을 돌려주어, 지어낸 값이 평균을 바꾸는지 출력할 수 있게 한다


# 주어진 데이터
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 한글이 깨지지 않게 읽고, 작업자번호 앞의 0이 사라지지 않게 글자로 읽는다
before = len(df)  # 처리 전 행 수를 저장해, 나중에 128 = 125 + 3처럼 빠진 행과 맞춰 본다
logs = []  # 열마다 다른 처리와 근거를 표로 만들려고, 기록을 담을 빈 리스트를 먼저 만든다

# ① 구역과 유형의 빈칸을 '구역 미상', '유형 미상'으로 채우기
df, zone_count, type_count = fill_unknown_labels(df)  # 함수를 호출해 구역·유형 빈칸을 채우고, 채우기 전 건수를 받아 기록에 쓴다
add_log(logs, "구역 빈칸", "구역 미상", zone_count, "발생은 확실함")  # 구역을 몰라도 이벤트는 있었으므로, 행을 빼지 않고 미상으로 채운 근거를 남긴다
add_log(logs, "유형 빈칸", "유형 미상", type_count, "발생은 확실함")  # 유형을 몰라도 이벤트는 있었으므로, 같은 이유로 미상 채우기 기록을 남긴다

# ② 신뢰도를 숫자로 바꾸고 1보다 큰 값은 100으로 나누기, 빈칸은 채우지 않기
df, percent_count, score_blank = convert_reliability(df)  # 함수를 호출해 신뢰도 단위를 맞추고, 나눈 건수와 빈칸 건수를 받는다
score_all = df["신뢰도"]  # 시각 문제 행을 빼기 전 신뢰도를 따로 기억해, 출력 예의 평균 0.786 / 0.762와 같은 기준으로 비교한다
add_log(logs, "신뢰도 단위", "100으로 나눔", percent_count, "퍼센트로 적힌 값")  # 81, 91처럼 1보다 큰 값은 퍼센트라서 나눴다는 근거를 남긴다
add_log(logs, "신뢰도 빈칸", "그대로 둠", score_blank, "측정값을 지어내지 않음")  # 빈칸을 0이나 평균으로 채우면 없는 측정을 만든 것이 되므로 그대로 둔 근거를 남긴다

# ③ 시각을 바꿀 수 없는 행은 따로 보관하고 본 표에서 빼기
df, removed = split_invalid_time(df)  # 함수를 호출해 시각이 있는 본 표와, 확인중·잘못된 날짜·빈 시각 행을 나눈다
time_count = len(removed)  # 따로 보관한 행 수를 세어, 본 표에서 뺀 건수로 기록한다
add_log(logs, "시각 문제", "본 표에서 뺌", time_count, "시간대 분석 불가")  # 시각이 없으면 주간·야간을 나눌 수 없으므로 본 표에서 뺀 근거를 남긴다
id_blank = df["작업자번호"].isna().sum()  # 본 표에 남은 행만 보고 번호 빈칸을 세어, 출력 예의 51건과 맞춘다
add_log(logs, "번호 빈칸", "그대로 둠", id_blank, "누구인지 확인 안 됨")  # 번호를 지어내 채우면 다른 사람으로 바뀔 수 있어, 빈칸인 채로 둔 근거를 남긴다

# ④ 항목, 처리, 건수, 근거를 표로 만들어 출력
log_df = pd.DataFrame(logs)  # 리스트에 쌓인 기록을 DataFrame으로 바꾸어, 항목·처리·건수·근거가 열인 표로 만든다
print(log_df)  # 처리 기록 표를 출력해, 열마다 채우기·빼기·그대로 두기를 어떻게 했는지 한눈에 보여 준다
print(f"행 수: {before} = {len(df)} + {time_count}")  # 전체 행 수가 남긴 행과 뺀 행의 합과 같은지 보여 주어, 기록이 사라지지 않았는지 확인한다

# ⑤ 신뢰도 빈칸을 0으로 채우면 평균이 어떻게 변하는지 비교해 출력
mean_keep, mean_zero = compare_reliability_mean(score_all)  # 빈칸을 뺀 평균과 0으로 채운 평균을 구해, 없는 값을 0으로 보면 숫자가 어떻게 바뀌는지 비교한다
print(f"신뢰도 평균: {mean_keep:.3f} / 0으로 채우면: {mean_zero:.3f}")  # 소수 셋째 자리까지 출력해, 출력 예처럼 0.786과 0.762를 나란히 보여 준다

print("--------------------------------")
#교수님 정답코드
import pandas as pd
# 주어진 데이터
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
log = []                                               # 처리 내역
def note(item, action, count, reason):                 # 내역 한 줄 추가
    log.append({"항목": item, "처리": action, "건수": int(count), "근거": reason})
note("구역 빈칸", "구역 미상", df["구역"].isna().sum(), "발생은 확실함")
note("유형 빈칸", "유형 미상", df["유형"].isna().sum(), "발생은 확실함")
df["구역"] = df["구역"].fillna("구역 미상")            # 세고 나서 채운다
df["유형"] = df["유형"].fillna("유형 미상")

score = pd.to_numeric(df["신뢰도"], errors="coerce")
note("신뢰도 단위", "100으로 나눔", (score > 1).sum(), "퍼센트로 적힌 값")
score.loc[score > 1] = score / 100                     # 81 → 0.81
df["신뢰도"] = score
note("신뢰도 빈칸", "그대로 둠", score.isna().sum(), "측정값을 지어내지 않음")

removed = df[df["시각"].isna()]                        # 뺀 행 보관
clean = df.dropna(subset=["시각"])
note("시각 문제", "본 표에서 뺌", len(removed), "시간대 분석 불가")
note("번호 빈칸", "그대로 둠", clean["작업자번호"].isna().sum(), "누구인지 확인 안 됨")

print(pd.DataFrame(log))
print("행 수:", len(df), "=", len(clean), "+", len(removed))
print("신뢰도 평균:", round(df["신뢰도"].mean(), 3), "/ 0으로 채우면:", round(df["신뢰도"].fillna(0).mean(), 3))